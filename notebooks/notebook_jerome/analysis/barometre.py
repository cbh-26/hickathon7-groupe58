"""
Baromètre comparatif des parlements – core analyses (HI!CKATHON 2026 – Hi! PARIS, LGPL v3).

Problématique: is the rise of emotionality a GLOBAL phenomenon driven by universal themes,
or does it depend mainly on the INSTITUTIONAL CULTURE of each parliament?

B0  Variance decomposition (Shapley R²): how much of emotion is explained by
    theme / period / parliament / theme x parliament.  -> the headline answer.
B1  Thematic convergence: per theme, trend of emotion in each parliament
    (same sign everywhere = global; opposite signs = institutional).
B2  Common shocks: emotion before vs after crises that hit every country at once
    (2008 financial crisis, 2015 refugee crisis, COVID 2020, Ukraine 2022).
B3  Rhetorical signatures: which lexical levers (we/they, confrontation, negation,
    intensifiers…) drive emotion in each parliament, plus the transcription bias
    table (exclamation marks are not transcribed the same way everywhere).

Usage:  HICK_DATA=~/Desktop/Hackathon python3 -m analysis.barometre
Outputs: outputs/B*.csv  (aggregated statistics only, no speech, no speaker)
"""
from __future__ import annotations

import argparse
from itertools import combinations
from math import factorial

import numpy as np
import pandas as pd

from src import config as C

COMMON_WINDOW = (2007, 2019)   # only period where the 4 parliaments are all observed
EVENTS = {
    "crise_financiere_2008": "2008-09-15",
    "crise_refugies_2015": "2015-09-01",
    "covid_2020": "2020-03-01",
    "guerre_ukraine_2022": "2022-02-24",
}
LEVERS = [  # computed on the English text -> comparable across parliaments
    "en_pronoun_we_density", "en_pronoun_they_density", "en_pronoun_you_density",
    "en_negation_density", "en_confrontation_density", "en_cooperation_density",
    "en_intensifier_density", "en_emphasis_density", "en_certainty_density",
    "en_hedging_density", "en_negative_frame_density", "en_positive_frame_density",
    "en_question_sentence_fraction",
]
PUNCT = ["exclamation_present", "question_present", "interruption_cue_present",
         "native_applause_cue", "native_laughter_cue"]


def _r2(y, X):
    if X.shape[1] == 0:
        return 0.0
    Xm = np.column_stack([np.ones(len(X)), X])
    beta, *_ = np.linalg.lstsq(Xm, y, rcond=None)
    resid = y - Xm @ beta
    return 1 - resid.var() / y.var()


# ---------------------------------------------------------------- B0
def variance_decomposition(df: pd.DataFrame, emo: str, window=COMMON_WINDOW,
                           max_rows: int = 300_000) -> pd.DataFrame:
    """Shapley decomposition of R² over 4 groups of fixed effects (exact, 2^4 fits)."""
    d = df[df.year.between(*window)].dropna(subset=[emo, "year"])
    if len(d) > max_rows:
        d = d.sample(max_rows, random_state=C.SEED)
    theme = pd.get_dummies(d["main_theme"], prefix="th", drop_first=True, dtype=float)
    groups = {
        "theme": theme,
        "period": pd.get_dummies(d["year"].astype(int), prefix="y", drop_first=True, dtype=float),
        "parliament": pd.get_dummies(d[C.SOURCE_COL], prefix="p", drop_first=True, dtype=float),
        "theme_x_parliament": pd.get_dummies(d["main_theme"] + "|" + d[C.SOURCE_COL],
                                             prefix="tp", drop_first=True, dtype=float),
    }
    y = d[emo].to_numpy(float)
    names = list(groups)
    cache = {}

    def r2_of(subset):
        key = tuple(sorted(subset))
        if key not in cache:
            mats = [groups[g].to_numpy() for g in key]
            cache[key] = _r2(y, np.hstack(mats) if mats else np.empty((len(y), 0)))
        return cache[key]

    n = len(names)
    shap = {}
    for g in names:
        others = [o for o in names if o != g]
        val = 0.0
        for k in range(n):
            for S in combinations(others, k):
                w = factorial(k) * factorial(n - k - 1) / factorial(n)
                val += w * (r2_of(S + (g,)) - r2_of(S))
        shap[g] = val
    out = pd.Series(shap, name="shapley_R2").to_frame()
    out["share_of_explained"] = out["shapley_R2"] / out["shapley_R2"].sum()
    out.loc["TOTAL"] = [r2_of(tuple(names)), 1.0]
    return out


# ---------------------------------------------------------------- B1
def thematic_convergence(df: pd.DataFrame, emo: str, min_n: int = 100) -> pd.DataFrame:
    """Trend per decade of emotion, by theme x parliament (OLS slope, with SE)."""
    rows = []
    for (th, src), g in df.dropna(subset=[emo, "year"]).groupby(["main_theme", C.SOURCE_COL]):
        if len(g) < min_n or g.year.nunique() < 5:
            continue
        x = (g.year.to_numpy(float) - 2000) / 10
        y = g[emo].to_numpy(float)
        X = np.column_stack([np.ones_like(x), x])
        beta, *_ = np.linalg.lstsq(X, y, rcond=None)
        e = y - X @ beta
        se = np.sqrt(e.var(ddof=2) / ((x - x.mean()) ** 2).sum())
        rows.append((th, src, len(g), beta[1], se))
    t = pd.DataFrame(rows, columns=["theme", "parliament", "n", "trend_per_decade", "se"])
    wide = t.pivot(index="theme", columns="parliament", values="trend_per_decade")
    signs = np.sign(wide)
    n_obs = wide.notna().sum(axis=1)
    wide["n_parliaments"] = n_obs
    wide["verdict"] = np.select(
        [n_obs < 2, signs.nunique(axis=1) == 1],
        ["insuffisant (< 2 parlements)", "global (même sens partout)"],
        "institutionnel (trajectoires opposées)")
    return t, wide


# ---------------------------------------------------------------- B2
def common_shocks(df: pd.DataFrame, emo: str, months: int = 6) -> pd.DataFrame:
    """Mean emotion `months` before vs after each event, per parliament (Welch 95% CI)."""
    d = df.dropna(subset=[emo]).copy()
    d["dt"] = pd.to_datetime(d[C.DATE_COL], errors="coerce")
    rows = []
    for name, date in EVENTS.items():
        t0 = pd.Timestamp(date)
        lo, hi = t0 - pd.DateOffset(months=months), t0 + pd.DateOffset(months=months)
        for src, g in d.groupby(C.SOURCE_COL):
            a = g.loc[g.dt.between(lo, t0, inclusive="left"), emo]
            b = g.loc[g.dt.between(t0, hi), emo]
            if len(a) < 30 or len(b) < 30:
                continue   # parliament not observed around this event (e.g. UK after 2019)
            diff = b.mean() - a.mean()
            se = np.sqrt(a.var() / len(a) + b.var() / len(b))
            rows.append((name, src, len(a), len(b), diff, diff - 1.96 * se, diff + 1.96 * se))
    return pd.DataFrame(rows, columns=["event", "parliament", "n_before", "n_after",
                                       "change", "ci_low", "ci_high"])


def monthly_series(df: pd.DataFrame, emo: str) -> pd.DataFrame:
    """Monthly mean emotion per parliament (for the event-study chart)."""
    d = df.dropna(subset=[emo]).copy()
    d["month"] = pd.to_datetime(d[C.DATE_COL], errors="coerce").dt.to_period("M").astype(str)
    return d.pivot_table(index="month", columns=C.SOURCE_COL, values=emo, aggfunc="mean")


# ---------------------------------------------------------------- B3
def rhetorical_signatures(df: pd.DataFrame, emo: str) -> pd.DataFrame:
    """Standardised OLS coefficients of lexical levers on emotion, per parliament."""
    levers = [c for c in LEVERS if c in df]
    out = {}
    for src, g in df.dropna(subset=[emo]).groupby(C.SOURCE_COL):
        X = g[levers].astype(float)
        X = (X - X.mean()) / X.std().replace(0, 1)
        y = (g[emo] - g[emo].mean()) / g[emo].std()
        Xm = np.column_stack([np.ones(len(X)), X.fillna(0).to_numpy()])
        beta, *_ = np.linalg.lstsq(Xm, y.to_numpy(float), rcond=None)
        out[src] = pd.Series(beta[1:], index=levers)
    return pd.DataFrame(out)


def transcription_bias(df: pd.DataFrame) -> pd.DataFrame:
    """Share of speeches with each punctuation / stage cue, per parliament."""
    cols = [c for c in PUNCT if c in df]
    return df.groupby(C.SOURCE_COL)[cols].mean()


# ---------------------------------------------------------------- data
def load_index_frames(nrows=None) -> pd.DataFrame:
    """Train + test + Italy speeches (only the columns the analyses need) + our emotion index."""
    from src.load import load_test, read_csv
    keep = {C.ID_COL, C.TEXT_COL, C.DATE_COL, C.SOURCE_COL, "log_n_words", *LEVERS, *PUNCT}
    parts = []
    for name, path in [("train", C.X_TRAIN), ("test", C.X_TEST), ("italia", C.X_ITALIA)]:
        idx_path = C.OUT_DIR / f"emotion_index_{name}.csv"
        if not (path.exists() and idx_path.exists()):
            continue
        X = load_test(path, nrows, usecols=lambda c: c in keep)
        idx = pd.read_csv(idx_path, usecols=[C.ID_COL] + C.TARGETS, nrows=nrows)
        X = X.merge(idx, on=C.ID_COL, how="inner")
        X[C.ID_COL] = name + "_" + X[C.ID_COL].astype(str)   # ids unique across files
        parts.append(X)
    return pd.concat(parts, ignore_index=True)


# ---------------------------------------------------------------- run all
if __name__ == "__main__":
    from analysis.fever import prepare
    from src.load import load_train

    ap = argparse.ArgumentParser()
    ap.add_argument("--emotion", default=C.TARGETS[0])
    ap.add_argument("--nrows", type=int, default=None)
    ap.add_argument("--index", action="store_true",
                    help="use our unsupervised emotion index (outputs/train_emotion_index.csv)")
    ap.add_argument("--proxy", action="store_true",
                    help="no targets yet: use the NRC lexicon scores (nrc_V_mean / nrc_A_mean) as emotion")
    a = ap.parse_args()
    if a.index:
        df = prepare(load_index_frames(a.nrows))
        a.emotion = C.TARGETS[1] if "arousal" in a.emotion else C.TARGETS[0]
        print(f"INDEX MODE: emotion = our unsupervised index ({a.emotion}), "
              f"{len(df):,} speeches: {df[C.SOURCE_COL].value_counts().to_dict()}")
    elif a.proxy:
        from src.load import read_csv
        df = prepare(read_csv(C.X_TRAIN, a.nrows))
        a.emotion = {"valence": "nrc_V_mean", "arousal": "nrc_A_mean"}.get(
            "arousal" if "arousal" in a.emotion else "valence")
        print(f"PROXY MODE: emotion = {a.emotion} (lexicon score, not the official target)")
    else:
        X, y = load_train(a.nrows)
        df = prepare(X.merge(y, on=C.ID_COL))
    o, e = C.OUT_DIR, a.emotion
    b0 = variance_decomposition(df, e); b0.to_csv(o / "B0_variance_decomposition.csv")
    b1, b1w = thematic_convergence(df, e); b1.to_csv(o / "B1_theme_trends.csv", index=False)
    b1w.to_csv(o / "B1_convergence_verdict.csv")
    b2 = common_shocks(df, e); b2.to_csv(o / "B2_common_shocks.csv", index=False)
    monthly_series(df, e).to_csv(o / "B2_monthly_series.csv")
    b3 = rhetorical_signatures(df, e); b3.to_csv(o / "B3_rhetorical_signatures.csv")
    tb = transcription_bias(df); tb.to_csv(o / "B3_transcription_bias.csv")
    pd.set_option("display.width", 200)
    for title, t in [("B0 variance decomposition", b0), ("B1 convergence", b1w),
                     ("B2 common shocks", b2), ("B3 signatures", b3), ("B3 transcription", tb)]:
        print(f"\n=== {title} ===\n", t.round(4))
