"""
Export a light text model + aggregated results for the static web page (HI!CKATHON 2026, LGPL v3).

The page (docs/index.html) re-implements sklearn's TfidfVectorizer + Ridge in ~40 lines of
JavaScript, so anyone can paste a speech and get valence / arousal instantly, with the words
that drive the score highlighted. No server, no API, no pre-trained model: frugal by design.

Only model weights and aggregated statistics are exported (no speech, no speaker).

Usage: python -m src.export_web            (after main.py train and analysis.fever)
"""
from __future__ import annotations

import json

import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import Ridge

from . import config as C
from .load import load_train

DOCS = C.ROOT / "docs" / "data"


def export_model(X: pd.DataFrame, y: pd.DataFrame, max_features: int = 30_000) -> dict:
    vec = TfidfVectorizer(ngram_range=(1, 2), min_df=5, max_features=max_features,
                          sublinear_tf=True, dtype=np.float32)
    M = vec.fit_transform(X[C.TEXT_COL].fillna(""))
    vocab = sorted(vec.vocabulary_, key=vec.vocabulary_.get)
    out = {"vocab": vocab, "idf": np.round(vec.idf_, 4).tolist(), "targets": {}}
    for t in C.TARGETS:
        r = Ridge(alpha=3.0, random_state=C.SEED).fit(M, y[t].to_numpy())
        pred = r.predict(M)
        out["targets"][t] = {
            "coef": np.round(r.coef_, 5).tolist(), "intercept": float(r.intercept_),
            # percentiles of the training predictions -> "hotter than x% of speeches"
            "quantiles": np.round(np.quantile(pred, np.linspace(0, 1, 101)), 5).tolist(),
        }
    DOCS.mkdir(parents=True, exist_ok=True)
    json.dump(out, open(DOCS / "model.json", "w"), separators=(",", ":"))
    return out


def export_results():
    """Copy aggregated analysis outputs (CSV from analysis/) into docs/data as JSON."""
    for name in ["R1_trend", "R2_gaps", "R3_theme_trends"]:
        p = C.OUT_DIR / f"{name}.csv"
        if p.exists():
            pd.read_csv(p).to_json(DOCS / f"{name}.json", orient="records")


if __name__ == "__main__":
    from .load import read_csv
    # no official targets: the web model learns our unsupervised index (src.unsupervised)
    X = read_csv(C.X_TRAIN, 200_000, usecols=[C.ID_COL, C.TEXT_COL])
    y = pd.read_csv(C.OUT_DIR / "emotion_index_train.csv", usecols=[C.ID_COL] + C.TARGETS)
    X = X.merge(y, on=C.ID_COL)
    export_model(X, X)
    export_results()
    print("written to", DOCS)
