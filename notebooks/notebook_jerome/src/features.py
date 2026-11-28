"""
Feature engineering (HI!CKATHON 2026 – Hi! PARIS, LGPL v3).

1. The ~340 organiser features (all numeric columns).
2. Context: parliament (categorical), year, month, day-of-week.
3. Theme features from the dictionary (src/themes.py).
4. Text stacking: Ridge on our own word+char TF-IDF of `clean_text`, fitted
   out-of-fold (no pre-trained model -> allowed by the rules).
"""
from __future__ import annotations

import numpy as np
import pandas as pd
from scipy import sparse
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import Ridge

from . import config as C
from .themes import tag_themes

SOURCES = ["assemblee", "senat", "uk_commons", "us_congress", "italia", "bundestag"]


def context_features(df: pd.DataFrame) -> pd.DataFrame:
    d = pd.to_datetime(df[C.DATE_COL], errors="coerce")
    out = pd.DataFrame(index=df.index)
    out["year"] = d.dt.year.astype("float32")
    out["month"] = d.dt.month.astype("float32")
    out["dow"] = d.dt.dayofweek.astype("float32")
    src = df[C.SOURCE_COL].astype(str)
    # fixed category list -> identical encoding at train and test time
    out["source_cat"] = pd.Categorical(src.where(src.isin(SOURCES), "other"),
                                       categories=SOURCES + ["other"])
    out["is_french"] = src.isin(["assemblee", "senat"]).astype(np.int8)
    return out


def base_features(df: pd.DataFrame, with_themes: bool = True) -> pd.DataFrame:
    """All non-text features for a raw dataframe."""
    num = df.drop(columns=[c for c in [C.ID_COL, C.TEXT_COL, C.DATE_COL, C.SOURCE_COL] if c in df])
    num = num.select_dtypes("number")
    parts = [num, context_features(df)]
    if with_themes:
        th = tag_themes(df[C.TEXT_COL]).drop(columns=["main_theme"])
        parts.append(th)
    return pd.concat(parts, axis=1)


class TextRidge:
    """Word (1-2g) + char (2-5g) TF-IDF -> Ridge, one per target."""

    def __init__(self, alpha: float = 3.0, max_features: int = 200_000):
        self.alpha = alpha
        self.word = TfidfVectorizer(ngram_range=(1, 2), min_df=3, max_features=max_features,
                                    sublinear_tf=True, dtype=np.float32)
        self.char = TfidfVectorizer(analyzer="char_wb", ngram_range=(2, 5), min_df=5,
                                    max_features=max_features, sublinear_tf=True, dtype=np.float32)

    def _mat(self, texts, fit=False):
        t = texts.fillna("")
        if fit:
            return sparse.hstack([self.word.fit_transform(t), self.char.fit_transform(t)]).tocsr()
        return sparse.hstack([self.word.transform(t), self.char.transform(t)]).tocsr()

    def fit(self, texts: pd.Series, Y: np.ndarray, sample_weight=None):
        M = self._mat(texts, fit=True)
        self.models = [Ridge(alpha=self.alpha, solver="sag", max_iter=200, random_state=C.SEED)
                       .fit(M, Y[:, j], sample_weight=sample_weight) for j in range(Y.shape[1])]
        return self

    def predict(self, texts: pd.Series) -> np.ndarray:
        M = self._mat(texts)
        return np.column_stack([m.predict(M) for m in self.models]).astype(np.float32)


def split_chunks(texts: pd.Series, chunk_words: int = 60):
    """Split each speech into consecutive chunks of ~`chunk_words` words.

    Returns (chunk_texts, doc_index, weights): weights = words in chunk / words in doc,
    so that sum of weights per document = 1 (a length-weighted mean, like the target).
    """
    chunks, doc_idx, w = [], [], []
    for i, t in enumerate(texts.fillna("").astype(str).to_numpy()):
        words = t.split()
        n = max(len(words), 1)
        for s in range(0, max(len(words), 1), chunk_words):
            part = words[s:s + chunk_words]
            chunks.append(" ".join(part))
            doc_idx.append(i)
            w.append(max(len(part), 1) / n)
    return chunks, np.asarray(doc_idx), np.asarray(w, dtype=np.float32)


class ChunkRidge(TextRidge):
    """Target-aligned representation (our key modelling idea).

    The target is a *length-weighted mean of chunk-level emotions*. A linear model on
    the weighted mean of chunk TF-IDF vectors is exactly a weighted mean of chunk-level
    linear scores -> the model has the same structure as the label it imitates
    (multiple-instance regression). Document-level TF-IDF does not: on long speeches
    l2-normalisation over the whole text dilutes local emotional bursts.
    """

    def __init__(self, chunk_words: int = 60, **kw):
        super().__init__(**kw)
        self.chunk_words = chunk_words

    def _mat(self, texts, fit=False):
        chunks, doc, w = split_chunks(texts, self.chunk_words)
        Mc = super()._mat(pd.Series(chunks), fit=fit)
        A = sparse.csr_matrix((w, (doc, np.arange(len(doc)))), shape=(len(texts), len(doc)))
        return (A @ Mc).tocsr()


def text_oof(texts: pd.Series, Y: np.ndarray, folds, model_cls=TextRidge) -> np.ndarray:
    """Out-of-fold Ridge predictions for the training set (avoids target leakage)."""
    oof = np.zeros_like(Y, dtype=np.float32)
    for tr, va in folds:
        oof[va] = model_cls().fit(texts.iloc[tr], Y[tr]).predict(texts.iloc[va])
    return oof


# text models stacked into the GBM (name -> class)
TEXT_MODELS = {"doc": TextRidge, "chunk": ChunkRidge}
