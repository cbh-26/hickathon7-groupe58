"""
« La fièvre est-elle française ? » – core analysis (HI!CKATHON 2026 – Hi! PARIS, LGPL v3).

R1  Trend: mean emotionality by parliament x year (raw).
R2  Parliament gaps "à thème égal": OLS with HC1 robust SEs
       emotion ~ parliament + year FE + theme dummies + log(length)
    reported BEFORE and AFTER controls. If the gap shrinks, the raw
    difference was composition (topics, length, period), not "fever".
R3  Within-theme trend: emotion ~ parliament*year_trend by main theme.

Input: one dataframe with id, date, source, clean_text, log_n_words and an
emotion column (true target on train, or model prediction on Italy/test).
Usage:  python -m analysis.fever --emotion valence_chunks_weighted_mean
"""
from __future__ import annotations

import argparse

import numpy as np
import pandas as pd

from src import config as C
from src.themes import tag_themes

REF = "assemblee"  # reference parliament for the gaps


def ols_hc1(y: np.ndarray, X: pd.DataFrame) -> pd.DataFrame:
    """OLS with heteroskedasticity-robust (HC1) standard errors, numpy only."""
    Xm = np.column_stack([np.ones(len(X)), X.to_numpy(float)])
    XtX_inv = np.linalg.pinv(Xm.T @ Xm)
    beta = XtX_inv @ Xm.T @ y
    e = y - Xm @ beta
    n, k = Xm.shape
    meat = (Xm * e[:, None] ** 2).T @ Xm
    se = np.sqrt(np.diag(XtX_inv @ meat @ XtX_inv) * n / (n - k))
    return pd.DataFrame({"coef": beta, "se": se, "t": beta / se},
                        index=["const"] + list(X.columns))


def prepare(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["year"] = pd.to_datetime(df[C.DATE_COL], errors="coerce").dt.year
    th = tag_themes(df[C.TEXT_COL])
    return pd.concat([df, th], axis=1)


def r1_trend(df, emo):
    return df.pivot_table(index="year", columns=C.SOURCE_COL, values=emo, aggfunc="mean")


def r2_gaps(df, emo, window=(2007, 2019)):
    d = df[df.year.between(*window)].dropna(subset=["year", emo])
    parl = pd.get_dummies(d[C.SOURCE_COL], prefix="parl", dtype=float).drop(columns=f"parl_{REF}")
    years = pd.get_dummies(d["year"].astype(int), prefix="y", drop_first=True, dtype=float)
    themes = d[[c for c in d if c.startswith("theme_") and not c.endswith("_score")]].astype(float)
    y = d[emo].to_numpy(float)
    raw = ols_hc1(y, parl).loc[parl.columns, ["coef", "se"]]
    ctrl = ols_hc1(y, pd.concat([parl, years, themes, d[["log_n_words"]]], axis=1))
    ctrl = ctrl.loc[parl.columns, ["coef", "se"]]
    res = raw.add_suffix("_raw").join(ctrl.add_suffix("_controlled"))
    res["share_explained_by_controls"] = 1 - res["coef_controlled"] / res["coef_raw"]
    return res


def r3_theme_trends(df, emo):
    rows = []
    for (src, th), g in df.dropna(subset=["year", emo]).groupby([C.SOURCE_COL, "main_theme"]):
        if len(g) < 200 or g.year.nunique() < 5:
            continue
        r = ols_hc1(g[emo].to_numpy(float), (g[["year"]] - 2000) / 10)
        rows.append((src, th, len(g), r.loc["year", "coef"], r.loc["year", "se"]))
    return pd.DataFrame(rows, columns=["source", "theme", "n", "trend_per_decade", "se"]) \
        .sort_values("trend_per_decade")


if __name__ == "__main__":
    from analysis.barometre import load_index_frames
    ap = argparse.ArgumentParser()
    ap.add_argument("--emotion", default=C.TARGETS[0])
    a = ap.parse_args()
    df = prepare(load_index_frames())
    out = C.OUT_DIR
    r1_trend(df, a.emotion).to_csv(out / "R1_trend.csv")
    r2_gaps(df, a.emotion).to_csv(out / "R2_gaps.csv")
    r3_theme_trends(df, a.emotion).to_csv(out / "R3_theme_trends.csv", index=False)
    print(r2_gaps(df, a.emotion).round(4))
