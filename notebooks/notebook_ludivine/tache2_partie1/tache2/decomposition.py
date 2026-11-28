"""
Tâche 2 — Verdict « thème ou parlement ? » (HI!CKATHON 2026 – Hi! PARIS, LGPL v3).

Modèle (niveau discours i) :
    emo_i = theme + annee + parlement + theme x parlement + longueur + e_i
avec des effets fixes (indicatrices). La décomposition de Shapley du R² répartit la
variance expliquée entre ces blocs ; elle est exacte (2^G ajustements) et somme au R² total.

Astuce exacte (statistiques suffisantes). Tous les régresseurs sont constants dans une
cellule c = (thème, année, parlement, décile de longueur). L'OLS au niveau discours est
donc identique à des moindres carrés pondérés (poids n_c) sur les moyennes de cellule :
    SC_expliquée(discours) = SC_expliquée(WLS cellules)
    SC_totale(discours)    = somme_c [ SC_intra_c + n_c (ybar_c - ybar)^2 ]
On travaille sur ~quelques milliers de cellules au lieu de centaines de milliers de
discours, sans échantillonnage et sans approximation (vérifié dans tests/).
Conséquence utile : les PARTS de Shapley sont les mêmes au niveau discours et au niveau
cellules ; seul le niveau du R² change (le reste = bruit individuel entre discours).

Incertitude : bootstrap par blocs (parlement x mois), stratifié par parlement. Les
discours d'une même séance/mois sont corrélés ; rééchantillonner des discours isolés
sous-estimerait fortement les intervalles.
"""
from __future__ import annotations

from itertools import combinations
from math import factorial

import numpy as np
import pandas as pd

from src import config as C

COMMON_WINDOW = (2007, 2019)
GLOBAL_BLOCKS = ("theme", "period")                       # même réaction partout
INSTITUTIONAL_BLOCKS = ("parliament", "theme_x_parliament")  # dépend du parlement


# ---------------------------------------------------------------- préparation
def prepare_frame(df: pd.DataFrame, emo: str, window=COMMON_WINDOW, themed_only: bool = True,
                  sources: list[str] | None = None, n_len_bins: int = 10) -> pd.DataFrame:
    """Périmètre d'analyse + variables de cellule (thème, année, parlement, décile de longueur)."""
    d = df[df["keep"] & df[emo].notna() & df["year"].between(*window)]
    if themed_only:
        d = d[d["main_theme"] != "none"]
    if sources is not None:
        d = d[d[C.SOURCE_COL].isin(sources)]
    d = d[[C.SOURCE_COL, "main_theme", "year", "month", "log_n_words", emo]].copy()
    d["year"] = d["year"].astype(int)
    # déciles de longueur calculés sur le périmètre poolé (même grille pour tous les parlements)
    d["len_bin"] = pd.qcut(d["log_n_words"].rank(method="first"), n_len_bins, labels=False)
    d["block"] = d[C.SOURCE_COL] + "|" + d["month"].astype(str)
    return d


def cell_block_stats(d: pd.DataFrame, emo: str) -> tuple[pd.DataFrame, np.ndarray, np.ndarray]:
    """Statistiques suffisantes par (cellule, bloc) : n, somme, somme des carrés.

    Retourne (cells, S, blk_source) : cells = une ligne par cellule ; S de forme
    (n_blocs, n_cellules, 3) ; blk_source = parlement de chaque bloc (pour la strate).
    """
    keys = [C.SOURCE_COL, "main_theme", "year", "len_bin"]
    y = d[emo].to_numpy(float)
    g = d.assign(_y=y, _y2=y * y).groupby(keys + ["block"], observed=True)
    agg = g.agg(n=("_y", "size"), s=("_y", "sum"), ss=("_y2", "sum")).reset_index()
    cells = agg[keys].drop_duplicates().reset_index(drop=True)
    cells["cell"] = np.arange(len(cells))
    agg = agg.merge(cells, on=keys)
    blocks = pd.Index(sorted(agg["block"].unique()))
    b = blocks.get_indexer(agg["block"])
    S = np.zeros((len(blocks), len(cells), 3))
    np.add.at(S, (b, agg["cell"].to_numpy()), agg[["n", "s", "ss"]].to_numpy(float))
    blk_source = np.array([x.split("|", 1)[0] for x in blocks])
    return cells, S, blk_source


def design_groups(cells: pd.DataFrame, use_length: bool = True) -> dict[str, np.ndarray]:
    """Indicatrices par bloc d'effets fixes, au niveau cellule (référence supprimée)."""
    def dummies(s):
        return pd.get_dummies(s, drop_first=True, dtype=float).to_numpy()
    groups = {
        "theme": dummies(cells["main_theme"]),
        "period": dummies(cells["year"]),
        "parliament": dummies(cells[C.SOURCE_COL]),
        "theme_x_parliament": dummies(cells["main_theme"] + "|" + cells[C.SOURCE_COL]),
    }
    if use_length:
        groups["length"] = dummies(cells["len_bin"])
    return groups


# ---------------------------------------------------------------- R² et Shapley
def _explained_ss(ybar: np.ndarray, w: np.ndarray, X: np.ndarray | None) -> tuple[float, int]:
    """SC expliquée d'une WLS (avec constante) des moyennes de cellule, poids w,
    et nombre de paramètres effectifs (rang, hors constante)."""
    m = w > 0
    ybar, w = ybar[m], w[m]
    grand = np.average(ybar, weights=w)
    if X is None or X.shape[1] == 0:
        return 0.0, 0
    Xm = np.column_stack([np.ones(m.sum()), X[m]])
    sw = np.sqrt(w)
    beta, _, rank, _ = np.linalg.lstsq(Xm * sw[:, None], ybar * sw, rcond=None)  # rang déficient géré
    fit = Xm @ beta
    return float(np.sum(w * (fit - grand) ** 2)), int(rank) - 1


def shapley_from_stats(stats: np.ndarray, groups: dict[str, np.ndarray], adjust: bool = True) -> dict:
    """stats (n_cellules, 3) -> Shapley R² niveau discours + R² total discours et cellules.

    adjust=True (défaut) : chaque SC expliquée est corrigée du sur-ajustement,
        SC_adj(S) = SC(S) - rang(S) * sigma2,  sigma2 = SC_résiduelle(modèle complet) / ddl,
    soit la logique du R² ajusté (estimateur sans biais de la SC de population sous bruit
    homoscédastique). Sans cette correction, le bloc thème x parlement, qui a le plus de
    paramètres, absorbe du bruit et le verdict penche mécaniquement vers « institutionnel ».
    """
    n, s, ss = stats[:, 0], stats[:, 1], stats[:, 2]
    N = n.sum()
    ybar = np.divide(s, n, out=np.zeros_like(s), where=n > 0)
    sst = ss.sum() - s.sum() ** 2 / N                       # SC totale, niveau discours
    ssb = np.sum(n * (ybar - s.sum() / N) ** 2)             # SC entre cellules
    names = list(groups)
    raw: dict[tuple, tuple[float, int]] = {}

    def fit(subset):
        key = tuple(sorted(subset))
        if key not in raw:
            X = np.hstack([groups[g] for g in key]) if key else None
            raw[key] = _explained_ss(ybar, n, X)
        return raw[key]

    full_ess, full_rank = fit(tuple(names))
    sigma2 = (sst - full_ess) / (N - full_rank - 1)

    def ess(subset):
        e, k = fit(subset)
        return e - k * sigma2 if adjust else e

    G = len(names)
    phi = {}
    for g in names:
        others = [o for o in names if o != g]
        v = 0.0
        for k in range(G):
            wk = factorial(k) * factorial(G - k - 1) / factorial(G)
            for S_ in combinations(others, k):
                v += wk * (ess(S_ + (g,)) - ess(S_))
        phi[g] = v / sst
    full = ess(tuple(names))
    return {"shapley": phi, "r2_speech": full / sst, "r2_cells": full / ssb if ssb > 0 else np.nan,
            "r2_speech_unadjusted": full_ess / sst, "n_params": full_rank, "n": N}


def summarise(res: dict) -> dict:
    phi = res["shapley"]
    tot = sum(phi.values())
    share = {k: v / tot for k, v in phi.items()}
    glob = sum(share.get(k, 0) for k in GLOBAL_BLOCKS)
    inst = sum(share.get(k, 0) for k in INSTITUTIONAL_BLOCKS)
    return {**{f"share_{k}": v for k, v in share.items()},
            **{f"r2_{k}": v for k, v in phi.items()},
            "share_global": glob, "share_institutional": inst,
            "r2_speech": res["r2_speech"], "r2_cells": res["r2_cells"],
            "r2_speech_unadjusted": res["r2_speech_unadjusted"]}


# ---------------------------------------------------------------- bootstrap par blocs
def block_bootstrap(S: np.ndarray, blk_source: np.ndarray, fn, n_boot: int = 200,
                    seed: int = C.SEED) -> pd.DataFrame:
    """Rééchantillonne les mois (avec remise) à l'intérieur de chaque parlement."""
    rng = np.random.default_rng(seed)
    strata = [np.flatnonzero(blk_source == s) for s in np.unique(blk_source)]
    rows = []
    for _ in range(n_boot):
        w = np.zeros(S.shape[0])
        for idx in strata:
            np.add.at(w, rng.choice(idx, size=len(idx), replace=True), 1.0)
        rows.append(fn(np.tensordot(w, S, axes=1)))
    return pd.DataFrame(rows)


def with_ci(point: dict, boot: pd.DataFrame, alpha: float = 0.05) -> pd.DataFrame:
    """IC percentile corrigés du biais bootstrap (intervalle décalé de -biais).

    Le rééchantillonnage duplique des mois entiers : un modèle à beaucoup de cellules
    ajuste mieux ces doublons, donc les R² bootstrap sont biaisés vers le haut. On mesure
    ce biais (moyenne bootstrap - estimation) et on recentre l'intervalle. Le biais est
    publié : s'il est grand devant l'erreur-type, les cellules sont trop petites.
    """
    est = pd.Series(point)
    bias = boot.mean() - est
    out = pd.DataFrame({"estimate": est})
    out["ci_low"] = boot.quantile(alpha / 2) - bias
    out["ci_high"] = boot.quantile(1 - alpha / 2) - bias
    out["boot_se"] = boot.std()
    out["boot_bias"] = bias
    return out


def variance_verdict(df: pd.DataFrame, emo: str, n_boot: int = 200, use_length: bool = True,
                     adjust: bool = True, **frame_kw) -> tuple[pd.DataFrame, dict]:
    """Décomposition + IC bootstrap + probabilité bootstrap que l'institutionnel domine."""
    d = prepare_frame(df, emo, **frame_kw)
    cells, S, blk_source = cell_block_stats(d, emo)
    groups = design_groups(cells, use_length=use_length)
    fn = lambda st: summarise(shapley_from_stats(st, groups, adjust=adjust))  # noqa: E731
    point = fn(S.sum(0))
    boot = block_bootstrap(S, blk_source, fn, n_boot=n_boot)
    table = with_ci(point, boot)
    diff = boot["share_institutional"] - boot["share_global"]
    diff = diff - (diff.mean() - (point["share_institutional"] - point["share_global"]))  # biais retiré
    p_inst = float((diff > 0).mean())
    per_cell = float(S[..., 0].sum() / len(cells))
    meta = {"emotion": emo, "n_speeches": int(S[..., 0].sum()), "n_cells": len(cells),
            "n_blocks": S.shape[0], "speeches_per_cell": per_cell,
            "adjusted": adjust, "parliaments": sorted(d[C.SOURCE_COL].unique()),
            "window": frame_kw.get("window", COMMON_WINDOW), "n_boot": n_boot,
            "p_boot_institutional_gt_global": p_inst,
            "verdict": ("aucun effet détectable (IC du R² contient 0)"
                        if table.loc["r2_speech", "ci_low"] <= 0 else
                        "culture institutionnelle" if p_inst >= 0.95 else
                        "phénomène global" if p_inst <= 0.05 else "non tranché (IC se recouvrent)"),
            "warning": (None if per_cell >= 20 else
                        f"{per_cell:.1f} discours par cellule (< 20) : modèle proche de la saturation, "
                        "résultat indicatif seulement (échantillon trop petit)")}
    return table, meta


# ---------------------------------------------------------------- écarts à thème égal
def parliament_gaps(df: pd.DataFrame, emo: str, ref: str = "assemblee", n_boot: int = 200,
                    **frame_kw) -> pd.DataFrame:
    """Écart de chaque parlement à `ref`, brut puis à thème, année et longueur égaux.

    Modèle additif (sans interaction) estimé en WLS sur les cellules ; IC par le même
    bootstrap par blocs. Les écarts sont aussi exprimés en écarts-types de l'émotion au
    niveau discours (taille d'effet comparable entre valence et arousal).
    """
    d = prepare_frame(df, emo, **frame_kw)
    cells, S, blk_source = cell_block_stats(d, emo)
    parl = pd.get_dummies(cells[C.SOURCE_COL], dtype=float)
    if ref not in parl:
        raise ValueError(f"parlement de référence absent : {ref}")
    parl = parl.drop(columns=ref)
    ctrl = np.hstack([pd.get_dummies(cells[c], drop_first=True, dtype=float).to_numpy()
                      for c in ("main_theme", "year", "len_bin")])
    names = list(parl.columns)

    def coefs(stats):
        n, s, ss = stats[:, 0], stats[:, 1], stats[:, 2]
        m = n > 0
        ybar = s[m] / n[m]
        sd = np.sqrt((ss.sum() - s.sum() ** 2 / n.sum()) / (n.sum() - 1))
        out = {}
        for label, X in (("raw", parl.to_numpy()), ("controlled", np.hstack([parl.to_numpy(), ctrl]))):
            Xm = np.column_stack([np.ones(m.sum()), X[m]])
            sw = np.sqrt(n[m])
            beta, *_ = np.linalg.lstsq(Xm * sw[:, None], ybar * sw, rcond=None)
            for j, p in enumerate(names):
                out[f"{p}|{label}"] = beta[1 + j]
                out[f"{p}|{label}_sd"] = beta[1 + j] / sd
        return out

    point = coefs(S.sum(0))
    boot = block_bootstrap(S, blk_source, coefs, n_boot=n_boot)
    t = with_ci(point, boot)
    t.index = pd.MultiIndex.from_tuples([tuple(i.split("|")) for i in t.index],
                                        names=["parliament", "model"])
    return t
