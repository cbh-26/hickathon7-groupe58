"""
Adversarial validation (HI!CKATHON 2026 – Hi! PARIS, LGPL v3).

Question: how was the test set cut from the data (random? by period? by parliament?).
We train a classifier to tell train rows from test rows.
  - AUC ~ 0.5  -> random split: plain KFold is a faithful validation.
  - AUC >> 0.5 -> shifted split: look at the top features (year? source?) and
                  use the matching validation scheme (`--scheme year` …).
This is what keeps us from over-fitting the public leaderboard with only 10 submissions.

Usage: python -m src.adversarial --nrows 100000
"""
from __future__ import annotations

import argparse

import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.inspection import permutation_importance
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import train_test_split

from . import config as C
from .features import base_features
from .load import load_test, read_csv


def adversarial(nrows: int | None = 100_000) -> dict:
    tr = read_csv(C.X_TRAIN, nrows)
    te = load_test(C.X_TEST, nrows)
    common = [c for c in te.columns if c in tr.columns]
    df = pd.concat([tr[common], te[common]], ignore_index=True)
    is_test = np.r_[np.zeros(len(tr)), np.ones(len(te))]
    F = base_features(df, with_themes=False)
    Xa, Xb, ya, yb = train_test_split(F, is_test, test_size=0.3, stratify=is_test, random_state=C.SEED)
    clf = HistGradientBoostingClassifier(max_iter=300, categorical_features="from_dtype",
                                         random_state=C.SEED).fit(Xa, ya)
    auc = roc_auc_score(yb, clf.predict_proba(Xb)[:, 1])
    sub = Xb.sample(min(5000, len(Xb)), random_state=C.SEED)
    imp = permutation_importance(clf, sub, yb[Xb.index.get_indexer(sub.index)], scoring="roc_auc",
                                 n_repeats=3, random_state=C.SEED)
    top = pd.Series(imp.importances_mean, index=sub.columns).sort_values(ascending=False).head(10)
    print(f"adversarial AUC = {auc:.3f}")
    print("top shifted features:\n", top.round(4))
    for col in ["year", "source_cat"]:
        print(f"\n{col} distribution (train vs test):")
        print(pd.crosstab(F[col], is_test, normalize="columns").round(3).head(40))
    return {"auc": auc, "top": top}


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--nrows", type=int, default=100_000)
    adversarial(ap.parse_args().nrows)
