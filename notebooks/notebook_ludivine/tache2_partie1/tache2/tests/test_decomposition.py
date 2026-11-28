"""
Tests d'exactitude de tache2.decomposition, sur données simulées (aucune donnée réelle).

    python -m pytest tache2/tests -q
"""
import numpy as np
import pandas as pd

from src import config as C
from tache2.decomposition import (cell_block_stats, design_groups, parliament_gaps,
                                  prepare_frame, shapley_from_stats, variance_verdict)


def _simulate(n=20_000, inst=0.3, theme=0.1, seed=0):
    rng = np.random.default_rng(seed)
    src = rng.choice(["assemblee", "senat", "uk_commons", "us_congress"], n)
    th = rng.choice(list("abcde"), n)
    year = rng.integers(2007, 2020, n)
    month = rng.integers(1, 13, n)
    logw = rng.normal(3.5, 1.0, n)
    eff_p = {"assemblee": 0.0, "senat": -inst, "uk_commons": inst, "us_congress": 2 * inst}
    eff_t = {k: theme * i for i, k in enumerate("abcde")}
    y = (np.vectorize(eff_p.get)(src) + np.vectorize(eff_t.get)(th) + 0.02 * (year - 2013)
         + 0.05 * logw + rng.normal(0, 1, n))
    return pd.DataFrame({C.SOURCE_COL: src, "main_theme": th, "year": year,
                         "month": [f"{a}-{b:02d}" for a, b in zip(year, month)],
                         "log_n_words": logw, "keep": True, "emo": y})


def _speech_level_r2(d, emo, groups_cols):
    """R² de l'OLS directe au niveau discours, pour comparaison."""
    X = [np.ones(len(d))]
    for c in groups_cols:
        X.append(pd.get_dummies(c, drop_first=True, dtype=float).to_numpy())
    X = np.column_stack(X)
    y = d[emo].to_numpy(float)
    beta, *_ = np.linalg.lstsq(X, y, rcond=None)
    return 1 - np.sum((y - X @ beta) ** 2) / np.sum((y - y.mean()) ** 2)


def test_cell_trick_equals_speech_level_ols():
    df = _simulate()
    d = prepare_frame(df, "emo", themed_only=False)
    cells, S, _ = cell_block_stats(d, "emo")
    res = shapley_from_stats(S.sum(0), design_groups(cells), adjust=False)
    direct = _speech_level_r2(d, "emo", [d["main_theme"], d["year"], d[C.SOURCE_COL],
                                         d["main_theme"] + "|" + d[C.SOURCE_COL], d["len_bin"]])
    assert abs(res["r2_speech"] - direct) < 1e-10
    assert abs(sum(res["shapley"].values()) - res["r2_speech"]) < 1e-10   # efficience de Shapley


def test_verdict_detects_institutional_and_global():
    t_inst, m_inst = variance_verdict(_simulate(inst=0.4, theme=0.0), "emo", n_boot=50, themed_only=False)
    assert m_inst["verdict"] == "culture institutionnelle"
    t_glob, m_glob = variance_verdict(_simulate(inst=0.0, theme=0.3), "emo", n_boot=50, themed_only=False)
    assert m_glob["verdict"] == "phénomène global"


def test_gaps_recover_true_effects():
    g = parliament_gaps(_simulate(n=40_000, inst=0.3), "emo", n_boot=50, themed_only=False)
    est = g.xs("controlled", level="model")["estimate"]
    for p, true in {"senat": -0.3, "uk_commons": 0.3, "us_congress": 0.6}.items():
        assert abs(est[p] - true) < 0.05, (p, est[p])
        lo, hi = g.loc[(p, "controlled"), ["ci_low", "ci_high"]]
        assert lo < true < hi


def test_adjustment_removes_overfitting_under_pure_noise():
    """Petit échantillon, aucun effet réel : sans correction, thème x parlement « explique »
    du bruit ; avec correction, le R² total est centré sur 0."""
    adj, raw = [], []
    for seed in range(20):
        df = _simulate(n=1_500, inst=0.0, theme=0.0, seed=seed)
        df["emo"] = np.random.default_rng(100 + seed).normal(size=len(df))
        d = prepare_frame(df, "emo", themed_only=False)
        cells, S, _ = cell_block_stats(d, "emo")
        g = design_groups(cells)
        raw.append(shapley_from_stats(S.sum(0), g, adjust=False)["r2_speech"])
        adj.append(shapley_from_stats(S.sum(0), g, adjust=True)["r2_speech"])
    assert np.mean(raw) > 0.015               # sans correction : R² ≈ k/N de bruit pur
    assert abs(np.mean(adj)) < 0.003          # corrigé : centré sur 0


def test_no_verdict_on_pure_noise():
    df = _simulate(n=3_000, inst=0.0, theme=0.0, seed=7)
    df["emo"] = np.random.default_rng(7).normal(size=len(df))
    _, meta = variance_verdict(df, "emo", n_boot=100, themed_only=False)
    assert meta["verdict"].startswith("aucun effet")
