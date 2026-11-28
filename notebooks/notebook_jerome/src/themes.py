"""
Theme tagging from the organisers' multilingual dictionary (HI!CKATHON 2026 – Hi! PARIS, LGPL v3).

Each speech gets, for each of the 10 themes:
  - theme_<k>_score : weighted number of dictionary hits per 100 words
                      (polysemous terms count 0.5)
  - theme_<k>       : 1 if at least one non-ambiguous hit or score >= 1 hit
and a `main_theme` column (argmax, or "none").
"""
from __future__ import annotations

import re
import unicodedata
from pathlib import Path

import numpy as np
import pandas as pd

from . import config as C

LANG_COLS = {"fr": "Terme (FR)", "en": "English", "it": "Italiano"}

# Words naming the chamber itself: every parliament says them all the time,
# so they measure "where" the speech is, not "what" it is about.
SELF_REFERENCE = {"senat", "senate", "senato", "parlement", "parliament", "parlamento",
                  "assemblee nationale", "camera dei deputati", "national assembly"}


def _is_acronym(term: str) -> bool:
    """UN, OTAN, PME, IA… must be matched case-sensitively (UN != 'un')."""
    t = str(term).strip()
    return len(t) <= 6 and t.isupper()


def _norm(s: str) -> str:
    """Lowercase, strip accents, normalise apostrophes and spaces."""
    s = unicodedata.normalize("NFKD", str(s).lower().replace("’", "'"))
    s = "".join(ch for ch in s if not unicodedata.combining(ch))
    return re.sub(r"\s+", " ", s).strip()


def load_dictionary(path: Path = C.THEMES_XLSX) -> pd.DataFrame:
    """Long table: theme, slug, term, lang, weight."""
    rows = []
    for sheet, df in pd.read_excel(path, sheet_name=None, header=None).items():
        header_row = df.index[df.iloc[:, 0].astype(str).str.strip() == "N°"][0]
        df.columns = df.iloc[header_row]
        df = df.iloc[header_row + 1:]
        slug = re.sub(r"[^a-z]+", "_", _norm(sheet[3:])).strip("_")
        for _, r in df.iterrows():
            weight = 0.5 if str(r.get("Polysémique", "")).strip().lower() == "oui" else 1.0
            for lang, col in LANG_COLS.items():
                term = r.get(col)
                if not (isinstance(term, str) and term.strip()):
                    continue
                acro = _is_acronym(term)
                t = term.strip() if acro else _norm(term)
                if t in SELF_REFERENCE:
                    continue
                rows.append((sheet[3:], slug, t, lang, weight, acro))
    cols = ["theme", "slug", "term", "lang", "weight", "acronym"]
    return pd.DataFrame(rows, columns=cols).drop_duplicates(["slug", "term"])


def _compile(terms: pd.DataFrame) -> list[tuple[re.Pattern, float, bool]]:
    """One regex per (weight, acronym) group. Acronyms run on the raw text."""
    out = []
    for (w, acro), grp in terms.groupby(["weight", "acronym"]):
        alts = sorted(grp["term"].unique(), key=len, reverse=True)
        b = r"[A-Za-z0-9]" if acro else r"[a-z0-9]"
        pat = rf"(?<!{b})(?:" + "|".join(re.escape(t) for t in alts) + rf")(?!{b})"
        out.append((re.compile(pat), float(w), bool(acro)))
    return out


def tag_themes(texts: pd.Series, dictionary: pd.DataFrame | None = None) -> pd.DataFrame:
    """Return theme features for a Series of raw speech texts (any of FR/EN/IT)."""
    dictionary = load_dictionary() if dictionary is None else dictionary
    raw = texts.fillna("").astype(str)
    norm = raw.map(_norm)
    n_words = norm.str.count(r"\S+").clip(lower=1)
    feats = {}
    for slug, grp in dictionary.groupby("slug", sort=True):
        hits = np.zeros(len(norm), dtype=np.float32)
        for pat, w, acro in _compile(grp):
            hits += w * (raw if acro else norm).str.count(pat).to_numpy(dtype=np.float32)
        feats[f"theme_{slug}_score"] = 100 * hits / n_words.to_numpy()
        feats[f"theme_{slug}"] = (hits >= 1).astype(np.int8)
    out = pd.DataFrame(feats, index=texts.index)
    score_cols = [c for c in out if c.endswith("_score")]
    best = out[score_cols].to_numpy().argmax(1)
    out["main_theme"] = np.where(out[score_cols].to_numpy().max(1) > 0,
                                 np.array([c[6:-6] for c in score_cols])[best], "none")
    out["n_themes"] = out[[c[:-6] for c in score_cols]].sum(1).astype(np.int8)
    return out
