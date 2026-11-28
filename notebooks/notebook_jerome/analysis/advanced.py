"""
Advanced analyses – what goes beyond "a model + a bar chart" (HI!CKATHON 2026 – Hi! PARIS, LGPL v3).

A1  Excess Emotionality Index (EEI)  -> answers track 1 literally:
    "emotionality beyond what the topic alone explains".
    EEI_i = emotion_i - E[emotion | topic profile, length], the expectation being learned
    out-of-fold on ALL parliaments pooled. EEI > 0: the speech is hotter than its subject.

A2  Shift-share decomposition of a change between two periods:
    Δ mean = composition effect (we talk more about hot topics)
           + within effect     (same topics, hotter tone)
           + interaction.
    -> "Is the fever real, or did the agenda change?"

A3  Structural break: year where the emotion series changes level the most,
    with a permutation p-value (block permutation of years). "When did the fever start?"

A4  Mondrian split-conformal intervals per parliament, from OOF residuals.
    Gives calibrated uncertainty on predictions, incl. Italy (no ground truth):
    we report Italy with the widest (most conservative) parliament interval.

All functions take a dataframe with: source, year, emotion column, theme_*_score columns,
log_n_words. Build it with analysis.fever.prepare(...).
"""
from __future__ import annotations

import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.model_selection import KFold

from src import config as C


# ---------------------------------------------------------------- A1
def excess_emotionality(df: pd.DataFrame, emo: str, n_folds: int = 5) -> pd.Series:
    """Out-of-fold residual of emotion on topic profile + length (pooled over parliaments)."""
    cols = [c for c in df if c.startswith("theme_") and c.endswith("_score")] + ["log_n_words"]
    X, y = df[cols].to_numpy(np.float32), df[emo].to_numpy(np.float32)
    expected = np.zeros_like(y)
    for tr, va in KFold(n_folds, shuffle=True, random_state=C.SEED).split(X):
        m = HistGradientBoostingRegressor(max_iter=300, learning_rate=0.05, random_state=C.SEED)
        expected[va] = m.fit(X[tr], y[tr]).predict(X[va])
    return pd.Series(y - expected, index=df.index, name=f"eei_{emo}")


def eei_table(df: pd.DataFrame, eei: pd.Series, by=("source", "year")) -> pd.DataFrame:
    """Mean EEI with 95% CI by group (e.g. parliament x year, or theme x period)."""
    g = eei.groupby([df[b] for b in by])
    out = g.agg(["mean", "std", "count"])
    out["ci95"] = 1.96 * out["std"] / np.sqrt(out["count"])
    return out.drop(columns="std")


# ---------------------------------------------------------------- A2
def shift_share(df: pd.DataFrame, emo: str, period_a, period_b, group: str = "main_theme") -> dict:
    """Decompose mean(emo | period_b) - mean(emo | period_a) over topic groups."""
    a = df[df.year.between(*period_a)]
    b = df[df.year.between(*period_b)]
    sa, sb = a[group].value_counts(normalize=True), b[group].value_counts(normalize=True)
    ma, mb = a.groupby(group)[emo].mean(), b.groupby(group)[emo].mean()
    keys = sa.index.union(sb.index)
    sa, sb = sa.reindex(keys, fill_value=0), sb.reindex(keys, fill_value=0)
    ma, mb = ma.reindex(keys).fillna(ma.mean()), mb.reindex(keys).fillna(mb.mean())
    comp = float(((sb - sa) * ma).sum())
    within = float((sa * (mb - ma)).sum())
    inter = float(((sb - sa) * (mb - ma)).sum())
    total = float(b[emo].mean() - a[emo].mean())
    by_group = pd.DataFrame({"share_a": sa, "share_b": sb, "mean_a": ma, "mean_b": mb,
                             "within_contrib": sa * (mb - ma)}).sort_values("within_contrib")
    return {"total": total, "composition": comp, "within": within, "interaction": inter,
            "check": comp + within + inter, "by_group": by_group}


# ---------------------------------------------------------------- A3
def structural_break(yearly: pd.Series, min_seg: int = 3, n_perm: int = 2000, seed: int = C.SEED):
    """Best single mean-shift break in a yearly series + permutation p-value."""
    y = yearly.dropna().sort_index()
    v = y.to_numpy(float)

    def best(arr):
        sse_best, k_best = np.inf, None
        for k in range(min_seg, len(arr) - min_seg + 1):
            sse = ((arr[:k] - arr[:k].mean()) ** 2).sum() + ((arr[k:] - arr[k:].mean()) ** 2).sum()
            if sse < sse_best:
                sse_best, k_best = sse, k
        return sse_best, k_best

    if len(v) < 2 * min_seg:
        return None
    sse, k = best(v)
    gain = ((v - v.mean()) ** 2).sum() - sse
    rng = np.random.default_rng(seed)
    perm_gains = []
    for _ in range(n_perm):
        p = rng.permutation(v)
        s, _ = best(p)
        perm_gains.append(((p - p.mean()) ** 2).sum() - s)
    pval = (1 + np.sum(np.array(perm_gains) >= gain)) / (1 + n_perm)
    return {"break_year": int(y.index[k]), "before": float(v[:k].mean()),
            "after": float(v[k:].mean()), "p_value": float(pval)}


# ---------------------------------------------------------------- A4
def mondrian_conformal(oof: pd.DataFrame, y: pd.DataFrame, source: pd.Series,
                       alpha: float = 0.1) -> pd.DataFrame:
    """Per-parliament (1-alpha) half-width of prediction intervals from OOF residuals."""
    rows = {}
    for t in C.TARGETS:
        r = (y[t].to_numpy() - oof[t].to_numpy())
        for s in source.unique():
            m = (source == s).to_numpy()
            n = m.sum()
            q = np.quantile(np.abs(r[m]), min(1.0, np.ceil((n + 1) * (1 - alpha)) / n))
            rows[(t, s)] = q
    out = pd.Series(rows).unstack(0)
    out.loc["italia (conservative)"] = out.max()
    return out
