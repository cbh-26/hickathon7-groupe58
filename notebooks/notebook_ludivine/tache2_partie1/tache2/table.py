"""
Tâche 2 — Table d'analyse (HI!CKATHON 2026 – Hi! PARIS, LGPL v3).

Construit UNE table, sans texte, qui sert à toutes les analyses de la tâche 2 :
    uid, file, id, source, date, year, month, n_words, log_n_words,
    theme_*_score, theme_*, main_theme, n_themes,
    leviers lexicaux (famille G), colonnes de biais de transcription (A/F),
    emo_valence, emo_arousal (+ emo_source : "proxy_nrc" ou "pred_task1"),
    drapeaux de filtrage (is_short, is_dup_extra, keep).

Choix de méthode (justifiés dans le paper) :
- Corpus = train + test (+ Italie en option). Le Congrès américain et le UK 2017–2019
  n'existent que dans le test : sans lui, pas de fenêtre commune à 4 parlements.
- Le texte sert uniquement à étiqueter les thèmes et à compter les mots, puis il est
  supprimé de la table : rien de ce qui sort d'ici ne permet de retrouver un discours.
- Les drapeaux de filtrage sont posés, pas appliqués : chaque analyse choisit son
  périmètre et le journal d'attrition (filter_log) documente ce qui est retiré.

Réutilise src/load.py et src/themes.py (code de Jérôme), sans les modifier.
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

from src import config as C
from src.load import load_test
from src.themes import tag_themes

LEVERS = [  # famille G, calculée sur la traduction anglaise -> comparable entre pays
    "en_pronoun_we_density", "en_pronoun_they_density", "en_pronoun_you_density",
    "en_negation_density", "en_confrontation_density", "en_cooperation_density",
    "en_intensifier_density", "en_emphasis_density", "en_certainty_density",
    "en_hedging_density", "en_negative_frame_density", "en_positive_frame_density",
    "en_question_sentence_fraction",
]
CTX = ["ctx_high_arousal_fraction", "ctx_extreme_negative_fraction"]  # famille H
BIAS = ["exclamation_present", "exclamation_density", "question_present",
        "interruption_cue_present", "native_applause_cue", "native_laughter_cue"]
PROXY = {"emo_valence": "nrc_V_mean", "emo_arousal": "nrc_A_mean"}
NEEDED = {C.ID_COL, C.TEXT_COL, C.DATE_COL, C.SOURCE_COL, "log_n_words",
          "nrc_word_coverage", *PROXY.values(), *LEVERS, *CTX, *BIAS}

DEFAULT_FILES = {"train": C.X_TRAIN, "test": C.X_TEST, "italia": C.X_ITALIA}


# ---------------------------------------------------------------- chargement
def load_corpus(files: dict[str, Path], nrows: int | None = None) -> pd.DataFrame:
    """Empile les fichiers. `uid` = "<fichier>_<id>" (les id de l'Italie = numéro de ligne)."""
    parts = []
    for name, path in files.items():
        path = Path(path)
        if not path.exists():
            print(f"[table] {name}: fichier absent ({path}), ignoré")
            continue
        df = load_test(path, nrows, usecols=lambda c: c in NEEDED)  # ajoute id/source si absents
        df.insert(0, "file", name)
        df.insert(0, "uid", name + "_" + df[C.ID_COL].astype(str))
        parts.append(df)
        print(f"[table] {name}: {len(df):,} lignes, {df[C.SOURCE_COL].value_counts().to_dict()}")
    if not parts:
        raise FileNotFoundError("Aucun fichier de données trouvé (définir HICK_DATA).")
    out = pd.concat(parts, ignore_index=True)
    assert out["uid"].is_unique, "uid non unique : deux fichiers partagent un nom ?"
    return out


# ---------------------------------------------------------------- émotion
def attach_emotion(df: pd.DataFrame, predictions: dict[str, Path] | None = None) -> pd.DataFrame:
    """Mesure d'émotion.

    predictions=None -> proxy lexical NRC (nrc_V_mean, nrc_A_mean), en attendant la tâche 1.
    predictions={"train": csv, "test": csv, "italia": csv} -> scores de la tâche 1 ; chaque
    CSV a les colonnes id + C.TARGETS (pour l'Italie : id = numéro de ligne de x_Italia).
    Les discours sans aucun mot NRC (fallback 0.5) sont mis à NaN en mode proxy : le
    lexique ne mesure rien sur eux, les garder écraserait la variance vers 0.5.
    """
    df = df.copy()
    if predictions is None:
        for emo, col in PROXY.items():
            df[emo] = df[col].astype(float)
        no_signal = df["nrc_word_coverage"].fillna(0).eq(0)
        df.loc[no_signal, list(PROXY)] = np.nan
        df["emo_source"] = "proxy_nrc"
        return df
    preds = []
    for name, path in predictions.items():
        p = pd.read_csv(path, usecols=[C.ID_COL] + C.TARGETS)
        p["uid"] = name + "_" + p[C.ID_COL].astype(str)
        preds.append(p.drop(columns=C.ID_COL))
    p = pd.concat(preds, ignore_index=True).rename(
        columns={C.TARGETS[0]: "emo_valence", C.TARGETS[1]: "emo_arousal"})
    assert p["uid"].is_unique, "prédictions en double"
    df = df.merge(p, on="uid", how="left", validate="one_to_one")
    miss = df["emo_valence"].isna().groupby(df["file"]).mean()
    print(f"[table] part des discours sans prédiction, par fichier : {miss.round(4).to_dict()}")
    df["emo_source"] = "pred_task1"
    return df


# ---------------------------------------------------------------- temps, thèmes, filtres
def add_time(df: pd.DataFrame) -> pd.DataFrame:
    dt = pd.to_datetime(df[C.DATE_COL], errors="coerce")
    df["year"] = dt.dt.year.astype("Int64")
    df["month"] = dt.dt.to_period("M").astype(str).where(dt.notna(), None)
    return df


def add_themes_and_drop_text(df: pd.DataFrame, min_short: int = 5, dup_short: int = 20,
                             chunk: int = 100_000) -> pd.DataFrame:
    """Thèmes (dictionnaire officiel), longueur, doublons ; puis suppression du texte."""
    text = df[C.TEXT_COL].fillna("").astype(str)
    df["n_words"] = text.str.count(r"\S+").astype(np.int32)        # longueur dans la langue d'origine
    norm = text.str.lower().str.replace(r"\s+", " ", regex=True).str.strip()
    key = pd.util.hash_pandas_object(pd.DataFrame({"s": df[C.SOURCE_COL], "t": norm}),
                                     index=False)
    df["is_dup_extra"] = key.duplicated(keep="first").to_numpy()   # 2e, 3e… occurrence dans le même parlement
    df["is_short"] = df["n_words"] < min_short
    df["is_short_dup"] = df["is_dup_extra"] & (df["n_words"] < dup_short)
    themes = pd.concat([tag_themes(text.iloc[i:i + chunk]) for i in range(0, len(text), chunk)])
    df = pd.concat([df.drop(columns=[C.TEXT_COL]), themes], axis=1)  # le texte quitte la table ici
    return df


def build_analysis_table(files: dict[str, Path] = DEFAULT_FILES, nrows: int | None = None,
                         predictions: dict[str, Path] | None = None,
                         min_words: int = 5, dup_short: int = 20) -> pd.DataFrame:
    df = load_corpus(files, nrows)
    df = add_time(df)
    df = attach_emotion(df, predictions)
    df = add_themes_and_drop_text(df, min_short=min_words, dup_short=dup_short)
    df["keep"] = ~df["is_short"] & ~df["is_short_dup"] & df["year"].notna()
    assert C.TEXT_COL not in df.columns
    return df


def filter_log(df: pd.DataFrame) -> pd.DataFrame:
    """Journal d'attrition par parlement (effectifs uniquement)."""
    g = df.groupby(C.SOURCE_COL)
    out = pd.DataFrame({
        "n_total": g.size(),
        "date_invalide": g["year"].apply(lambda s: s.isna().sum()),
        "court_<min_words": g["is_short"].sum(),
        "doublon_court": g["is_short_dup"].sum(),
        "emotion_manquante": g["emo_valence"].apply(lambda s: s.isna().sum()),
        "n_garde": g["keep"].sum(),
        "avec_theme": g["main_theme"].apply(lambda s: (s != "none").sum()),
    })
    out["part_gardee"] = out["n_garde"] / out["n_total"]
    return out


def coverage(df: pd.DataFrame, window=(2007, 2019)) -> pd.DataFrame:
    """Nombre de discours gardés par parlement x année dans la fenêtre commune."""
    d = df[df["keep"] & df["year"].between(*window)]
    return d.pivot_table(index="year", columns=C.SOURCE_COL, values="uid",
                         aggfunc="count", fill_value=0)
