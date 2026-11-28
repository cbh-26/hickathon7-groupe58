"""
Data loading utilities (HI!CKATHON 2026 – Hi! PARIS, LGPL v3).
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

from . import config as C


def read_csv(path: Path, nrows: int | None = None, usecols=None) -> pd.DataFrame:
    """Read a CSV and downcast float64 -> float32 to halve memory."""
    df = pd.read_csv(path, nrows=nrows, usecols=usecols)
    floats = df.select_dtypes("float64").columns
    df[floats] = df[floats].astype(np.float32)
    return df


def load_train(nrows: int | None = None) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Return (X, y). Works whether targets are in a separate file or inside X."""
    X = read_csv(C.X_TRAIN, nrows)
    if all(t in X.columns for t in C.TARGETS):
        y = X[[C.ID_COL] + C.TARGETS].copy()
        X = X.drop(columns=C.TARGETS)
    else:
        y = read_csv(C.Y_TRAIN, nrows)
        X = X.merge(y[[C.ID_COL]], on=C.ID_COL, how="inner")
        y = y.set_index(C.ID_COL).loc[X[C.ID_COL]].reset_index()
    return X.reset_index(drop=True), y.reset_index(drop=True)


def load_test(path: Path = C.X_TEST, nrows: int | None = None, usecols=None) -> pd.DataFrame:
    df = read_csv(path, nrows, usecols)
    # x_Italia.csv has no `id` and no `source` column: add them so the pipeline runs unchanged
    if C.SOURCE_COL not in df:
        df[C.SOURCE_COL] = "italia"
    if C.ID_COL not in df:
        df.insert(0, C.ID_COL, range(len(df)))
    return df


def describe_targets(y: pd.DataFrame) -> pd.DataFrame:
    """Quick sanity check of the targets (range, correlation)."""
    print(y[C.TARGETS].describe().T)
    print("corr valence/arousal:", y[C.TARGETS].corr().iloc[0, 1].round(3))
    return y[C.TARGETS].describe()
