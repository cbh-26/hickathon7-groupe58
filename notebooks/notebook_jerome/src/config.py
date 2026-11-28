"""
The present code is developed during a contest called « HI!CKATHON » organized at the
request of HEC Paris and Institut Polytechnique de Paris, in the context of the Hi ! PARIS Center.
License: LGPL v3.

Central configuration: paths, targets, seeds. Edit the paths here only.
"""
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
# Data folder: default ./data, or any folder via the HICK_DATA environment variable, e.g.
#   HICK_DATA=~/Desktop/Hackathon python main.py train
DATA_DIR = Path(os.path.expanduser(os.environ.get("HICK_DATA", ROOT / "data")))
OUT_DIR = ROOT / "outputs"        # models, OOF predictions, submissions
OUT_DIR.mkdir(exist_ok=True)


def find(name: str) -> Path:
    """Case-insensitive lookup (x_Italia.csv == x_italia.csv), works on Mac and Linux."""
    for folder in (DATA_DIR, ROOT / "data"):
        if folder.exists():
            for p in folder.iterdir():
                if p.name.lower() == name.lower():
                    return p
    return DATA_DIR / name


X_TRAIN = find("x_train_final.csv")
Y_TRAIN = find("y_train_final.csv")   # only used if the targets are not inside X_TRAIN
X_TEST = find("x_test_final.csv")
X_ITALIA = find("x_italia.csv")
TEMPLATE = find("y_test_zero.csv")
THEMES_XLSX = find("dictionnaire_thematiques_parlement.xlsx")

ID_COL = "id"
TEXT_COL = "clean_text"
DATE_COL = "date"
SOURCE_COL = "source"
TARGETS = ["valence_chunks_weighted_mean", "arousal_chunks_weighted_mean"]

SEED = 42
N_FOLDS = 5
