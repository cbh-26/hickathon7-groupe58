"""
Unsupervised emotionality index – no labels available (HI!CKATHON 2026 – Hi! PARIS, LGPL v3).

Problem: the lexicon scores nrc_V_mean / nrc_A_mean are unbiased but VERY noisy for short
speeches (<= 2 recognised words: spread ~6x larger than with > 30 words).

Estimator (class `EmotionIndex`) = multi-view distant supervision + empirical-Bayes weighting.

 1. Measurement noise of each lexicon score:   s_i² = nrc_X_std_i² / n_hits_i
 2. Two "views" learn to predict the lexicon score WITHOUT any lexicon-derived feature,
    weighted by reliability (long speeches count more), out-of-fold:
      - text view    : TF-IDF (document + chunk-aligned) Ridge on the original-language text
      - feature view : gradient boosting on the non-lexicon measures (length, punctuation,
                       pronouns, GloVe means, TF-IDF SVD…) + parliament + year
 3. Views blended by least squares on RELIABLE speeches (lexicon ≈ truth there).
 4. Noise model by method of moments on all speeches:  E[(lexicon - prior)²] = a + b·s_i²
    (a = prior error variance; b < 1 because the text view shares words with the lexicon)
 5. Precision-weighted posterior (Gaussian empirical Bayes):
        w_i = a / (a + b·s_i²)      score_i = w_i · lexicon_i + (1 - w_i) · prior_i
    Long speeches keep their lexicon score; short ones lean on what their wording predicts.

The model is fitted once (`fit`), saved (`save`), and applied to any file (`predict`):
this is what is run live on 10 000 rows during the code assessment.
"""
from __future__ import annotations

import json
import time
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.model_selection import KFold

from . import config as C
from .features import ChunkRidge, TextRidge, context_features
from .load import load_test, read_csv

try:
    import lightgbm as lgb
    HAS_LGB = True
except ImportError:  # fallback so the pipeline runs anywhere
    from sklearn.ensemble import HistGradientBoostingRegressor
    HAS_LGB = False

AXES = {  # output column -> (lexicon mean column, lexicon std column)
    C.TARGETS[0]: ("nrc_V_mean", "nrc_V_std"),
    C.TARGETS[1]: ("nrc_A_mean", "nrc_A_std"),
}
RELIABLE_HITS = 30          # >= 30 lexicon words: lexicon score taken as ~truth
MODEL_PATH = C.OUT_DIR / "emotion_index_model.joblib"


# ====================================================================== noise model
def hits_of(df: pd.DataFrame) -> np.ndarray:
    """Number of words of the speech found in the NRC lexicon."""
    return np.expm1(df["nrc_hit_count_log"].to_numpy(float)).clip(min=0)


def noise_var(df: pd.DataFrame, mean_col: str, std_col: str, floor: float) -> np.ndarray:
    """Sampling variance of the lexicon mean of each speech (inf if no recognised word).

    `floor` replaces the word-score std of speeches with < 2 lexicon words (std undefined).
    """
    hits = hits_of(df)
    sd = df[std_col].fillna(0).to_numpy(float)
    sd = np.where(hits >= 2, sd, floor)
    with np.errstate(divide="ignore"):
        return np.where(hits > 0, sd ** 2 / np.maximum(hits, 1), np.inf)


def std_floor(df: pd.DataFrame, std_col: str) -> float:
    hits = hits_of(df)
    return float(np.nanmedian(df[std_col].to_numpy(float)[hits >= 5])) if (hits >= 5).any() else 0.2


def fit_weights(nv: np.ndarray) -> np.ndarray:
    """Training weights for the views: inverse noise, capped, scaled to [0, 1]."""
    finite = nv[np.isfinite(nv)]
    w = 1.0 / np.maximum(nv, np.percentile(finite, 5))
    w[~np.isfinite(w)] = 0.0
    return w / w.max()


def non_lexicon_features(df: pd.DataFrame) -> pd.DataFrame:
    """Companion measures NOT derived from the NRC lexicon (so we do not copy its noise)."""
    drop = {C.ID_COL, C.TEXT_COL, C.DATE_COL, C.SOURCE_COL}
    cols = [c for c in df.columns if c not in drop and not c.startswith(("nrc_", "ctx_"))]
    return pd.concat([df[cols].select_dtypes("number"), context_features(df)], axis=1)


def make_gbm():
    if HAS_LGB:
        return lgb.LGBMRegressor(n_estimators=600, learning_rate=0.05, num_leaves=63,
                                 min_child_samples=100, feature_fraction=0.6, bagging_fraction=0.8,
                                 bagging_freq=1, verbose=-1, random_state=C.SEED, n_jobs=-1)
    return HistGradientBoostingRegressor(max_iter=400, learning_rate=0.06, max_leaf_nodes=63,
                                         categorical_features="from_dtype", random_state=C.SEED)


def method_of_moments(y, prior, nv) -> tuple[float, float]:
    """Fit E[(y - prior)²] = a + b·nv on 20 quantile bins of nv (weighted least squares)."""
    ok = np.isfinite(nv)
    e2 = (y - prior) ** 2
    bins = pd.qcut(nv[ok], 20, duplicates="drop")
    g = pd.DataFrame({"nv": nv[ok], "e2": e2[ok]}).groupby(bins, observed=True)
    m, n = g.mean(), np.sqrt(g.size().to_numpy(float))
    X = np.column_stack([np.ones(len(m)), m["nv"]]) * n[:, None]
    (a, b), *_ = np.linalg.lstsq(X, m["e2"].to_numpy() * n, rcond=None)
    return max(float(a), 1e-6), float(np.clip(b, 0.05, 1.0))


# ====================================================================== model
class EmotionIndex:
    """Label-free valence / arousal estimator. `fit` once, `save`, then `predict` any file."""

    def __init__(self, fit_rows: int = 200_000, n_folds: int = 5):
        self.fit_rows, self.n_folds = fit_rows, n_folds
        self.axes: dict = {}          # per output column: fitted models + noise parameters
        self.feature_columns: list = []
        self.report: dict = {}

    # ------------------------------------------------------------------ fit
    def fit(self, train: pd.DataFrame) -> "EmotionIndex":
        t0 = time.time()
        df = train.sample(min(self.fit_rows, len(train)), random_state=C.SEED).reset_index(drop=True)
        folds = list(KFold(self.n_folds, shuffle=True, random_state=C.SEED).split(df))
        F = non_lexicon_features(df)
        self.feature_columns = list(F.columns)
        reliable = hits_of(df) >= RELIABLE_HITS
        print(f"fitting on {len(df):,} speeches ({reliable.sum():,} reliable)")
        for axis, (mcol, scol) in AXES.items():
            floor = std_floor(df, scol)
            nv = noise_var(df, mcol, scol, floor)
            y = df[mcol].to_numpy(np.float32)
            w = fit_weights(nv)
            # text view: OOF predictions + full models
            oof_text = np.zeros(len(df))
            text_models = []
            for cls in (TextRidge, ChunkRidge):
                for tr, va in folds:
                    m = cls().fit(df[C.TEXT_COL].iloc[tr], y[tr, None], sample_weight=w[tr])
                    oof_text[va] += m.predict(df[C.TEXT_COL].iloc[va])[:, 0] / 2
                text_models.append(cls().fit(df[C.TEXT_COL], y[:, None], sample_weight=w))
            # feature view: OOF predictions, fold models averaged at inference
            oof_feat = np.zeros(len(df))
            gbms = []
            for tr, va in folds:
                g = make_gbm().fit(F.iloc[tr], y[tr], sample_weight=w[tr])
                oof_feat[va] = g.predict(F.iloc[va])
                gbms.append(g)
            # blends fitted where the lexicon is reliable
            V = np.column_stack([oof_text, oof_feat])
            coef, *_ = np.linalg.lstsq(np.column_stack([np.ones(reliable.sum()), V[reliable]]),
                                       y[reliable], rcond=None)
            coef_text = np.polyfit(oof_text[reliable], y[reliable], 1)
            prior = coef[0] + V @ coef[1:]
            a, b = method_of_moments(y, prior, nv)
            a_t, b_t = method_of_moments(y, np.polyval(coef_text, oof_text), nv)
            self.axes[axis] = dict(text_models=text_models, gbms=gbms, coef=coef, coef_text=coef_text,
                                   a=a, b=b, a_text=a_t, b_text=b_t, floor=floor)
            self.report[axis] = {
                "corr_text_reliable": float(np.corrcoef(oof_text[reliable], y[reliable])[0, 1]),
                "corr_features_reliable": float(np.corrcoef(oof_feat[reliable], y[reliable])[0, 1]),
                "corr_blend_reliable": float(np.corrcoef(prior[reliable], y[reliable])[0, 1]),
                "blend_coef": [float(c) for c in coef], "prior_error_var_a": a,
                "noise_calibration_b": b, "n_fit": len(df), "n_reliable": int(reliable.sum()),
            }
            print(f"  [{axis[:7]}] reliable-speech corr: text={self.report[axis]['corr_text_reliable']:.3f} "
                  f"features={self.report[axis]['corr_features_reliable']:.3f} "
                  f"blend={self.report[axis]['corr_blend_reliable']:.3f} | a={a:.2e} b={b:.2f}")
        self.report["fit_minutes"] = round((time.time() - t0) / 60, 1)
        return self

    # ------------------------------------------------------------------ predict
    def _priors(self, df: pd.DataFrame, axis: str) -> tuple[np.ndarray, np.ndarray]:
        p = self.axes[axis]
        text = np.mean([m.predict(df[C.TEXT_COL])[:, 0] for m in p["text_models"]], axis=0)
        F = non_lexicon_features(df).reindex(columns=self.feature_columns)
        feat = np.mean([g.predict(F) for g in p["gbms"]], axis=0)
        return p["coef"][0] + np.column_stack([text, feat]) @ p["coef"][1:], np.polyval(p["coef_text"], text)

    @staticmethod
    def _posterior(df, prior, mcol, scol, a, b, floor):
        nv = b * noise_var(df, mcol, scol, floor)
        finite = np.isfinite(nv)                              # False: no lexicon word in speech
        nvf = np.where(finite, nv, 0.0)
        w = np.where(finite, a / (a + nvf), 0.0)              # weight on the lexicon score
        lex = np.nan_to_num(df[mcol].to_numpy(float), nan=0.0)
        post_var = np.where(finite, w * nvf, a)               # posterior variance
        return w * lex + (1 - w) * prior, w, post_var

    def predict(self, df: pd.DataFrame, variant: str = "multiview") -> pd.DataFrame:
        """Scores for any dataframe with the organisers' columns.

        variant: 'multiview' (main), 'text_only', or 'lexicon' (raw NRC score, baseline).
        """
        out = pd.DataFrame({C.ID_COL: df[C.ID_COL].values})
        for axis, (mcol, scol) in AXES.items():
            if variant == "lexicon":
                out[axis] = df[mcol].to_numpy(float)
                continue
            p = self.axes[axis]
            prior_mv, prior_txt = self._priors(df, axis)
            if variant == "text_only":
                out[axis] = self._posterior(df, prior_txt, mcol, scol, p["a_text"], p["b_text"], p["floor"])[0]
            else:
                score, w, pv = self._posterior(df, prior_mv, mcol, scol, p["a"], p["b"], p["floor"])
                out[axis], out[f"reliability_{axis}"], out[f"post_sd_{axis}"] = score, w, np.sqrt(pv)
        return out

    def error_by_length(self, df: pd.DataFrame, pred: pd.DataFrame, axis: str) -> pd.DataFrame:
        """Expected RMSE vs the latent emotion: raw lexicon vs our score, by lexicon word count."""
        mcol, scol = AXES[axis]
        p = self.axes[axis]
        nv = p["b"] * noise_var(df, mcol, scol, p["floor"])
        bins = pd.cut(hits_of(df), [-1, 0, 2, 5, 10, 30, np.inf],
                      labels=["0", "1-2", "3-5", "6-10", "11-30", ">30"])
        t = pd.DataFrame({"bin": bins, "raw": np.where(np.isfinite(nv), nv, np.nan),
                          "ours": pred[f"post_sd_{axis}"].to_numpy() ** 2,
                          "w": pred[f"reliability_{axis}"].to_numpy()})
        g = t.groupby("bin", observed=True)
        return pd.DataFrame({"n": g.size(), "weight_on_lexicon": g["w"].mean(),
                             "rmse_raw_lexicon": np.sqrt(g["raw"].mean()),
                             "rmse_ours": np.sqrt(g["ours"].mean())}).round(4)

    # ------------------------------------------------------------------ persistence
    def save(self, path: Path = MODEL_PATH) -> Path:
        joblib.dump(self, path, compress=3)
        json.dump(self.report, open(C.OUT_DIR / "unsupervised_report.json", "w"), indent=1)
        return path

    @staticmethod
    def load(path: Path = MODEL_PATH) -> "EmotionIndex":
        return joblib.load(path)


# ====================================================================== I/O helpers
def write_submission(pred: pd.DataFrame, name: str) -> Path:
    """Fill the official template (same ids, same order, same columns) and check it."""
    tpl = pd.read_csv(C.TEMPLATE)
    sub = tpl[[C.ID_COL]].merge(pred[[C.ID_COL] + C.TARGETS], on=C.ID_COL, how="left")
    missing = int(sub[C.TARGETS].isna().any(axis=1).sum())
    sub[C.TARGETS] = sub[C.TARGETS].fillna(pred[C.TARGETS].mean())
    assert len(sub) == len(tpl) and (sub[C.ID_COL].values == tpl[C.ID_COL].values).all()
    path = C.OUT_DIR / f"submission_{name}.csv"
    sub[tpl.columns].to_csv(path, index=False)
    print(f"written {path.name}: {len(sub):,} rows" + (f" ({missing:,} ids not predicted -> mean)" if missing else ""))
    return path


def fit_and_submit(nrows: int | None = None, fit_rows: int = 200_000) -> EmotionIndex:
    """Full pipeline: fit on x_train, save the model, score test / train / Italy, write submissions."""
    model = EmotionIndex(fit_rows=fit_rows).fit(read_csv(C.X_TRAIN, nrows))
    print("model saved:", model.save())
    frames = {"train": C.X_TRAIN, "test": C.X_TEST, "italia": C.X_ITALIA}
    for name, path in frames.items():
        if not path.exists():
            continue
        df = load_test(path, nrows)
        pred = model.predict(df)
        pred.assign(**{c: df[c].values for c in [C.DATE_COL, C.SOURCE_COL]}) \
            .to_csv(C.OUT_DIR / f"emotion_index_{name}.csv", index=False)   # used by the analyses
        if name == "test":
            for axis in AXES:
                tab = model.error_by_length(df, pred, axis)
                model.report[axis]["expected_error_by_length_test"] = tab.reset_index().to_dict("records")
                print(f"\n[{axis}] expected error by number of lexicon words (test)\n{tab}")
            write_submission(pred, "C_multiview")
            write_submission(model.predict(df, "text_only"), "B_text_only")
            write_submission(model.predict(df, "lexicon"), "A_lexicon")
    model.save()
    return model


def predict_file(path: Path, nrows: int | None = 10_000, out: Path | None = None) -> pd.DataFrame:
    """Code assessment: preprocessing + inference of the saved model on any CSV (default 10 000 rows)."""
    t0 = time.time()
    if MODEL_PATH.exists():
        model = EmotionIndex.load()
    else:  # safety net for the live assessment: small model fitted on the spot
        print("no saved model found -> fitting a small one on 10 000 train rows (a few minutes)")
        model = EmotionIndex(fit_rows=10_000).fit(read_csv(C.X_TRAIN, 10_000))
        model.save()
    df = load_test(Path(path), nrows)
    pred = model.predict(df)[[C.ID_COL] + C.TARGETS]
    out = out or C.OUT_DIR / f"predictions_{Path(path).stem}.csv"
    pred.to_csv(out, index=False)
    print(f"{len(pred):,} rows predicted in {time.time() - t0:.1f}s -> {out}")
    print(pred[C.TARGETS].describe().round(4))
    return pred
