"""
The present code is developed during a contest called « HI!CKATHON » organized at the
request of HEC Paris and Institut Polytechnique de Paris, in the context of the Hi ! PARIS Center.
License: LGPL v3.

Groupe 58 – Baromètre comparatif des parlements.
No training labels are provided: valence / arousal are estimated with a label-free
empirical-Bayes index (see src/unsupervised.py for the method).

Usage (set the data folder once:  export HICK_DATA=~/Desktop/Hackathon)
-----
    python main.py fit                         # fit + save the model, write the 3 submissions
    python main.py fit --nrows 20000           # quick end-to-end test
    python main.py predict sample_x_test.csv   # CODE ASSESSMENT: inference on 10 000 rows
    python main.py analyze                     # answers to our research question (outputs/B*.csv)
"""
import argparse
import subprocess
import sys
from pathlib import Path

from src import config as C
from src.unsupervised import fit_and_submit, predict_file


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)

    f = sub.add_parser("fit", help="fit the emotion index, save it, write submissions")
    f.add_argument("--nrows", type=int, default=None, help="rows read per file (quick test)")
    f.add_argument("--fit-rows", type=int, default=200_000, help="train rows used to fit")

    pr = sub.add_parser("predict", help="apply the saved model to any CSV")
    pr.add_argument("input", help="CSV path, or a file name inside HICK_DATA")
    pr.add_argument("--nrows", type=int, default=10_000)
    pr.add_argument("--output", default=None)

    an = sub.add_parser("analyze", help="research-question analyses on the emotion index")
    an.add_argument("--emotion", choices=["valence", "arousal"], default="valence")
    an.add_argument("--nrows", type=int, default=None)

    a = p.parse_args()
    if a.cmd == "fit":
        fit_and_submit(a.nrows, a.fit_rows)
    elif a.cmd == "predict":
        path = Path(a.input)
        path = path if path.exists() else C.find(a.input)
        predict_file(path, a.nrows, Path(a.output) if a.output else None)
    else:
        cmd = [sys.executable, "-m", "analysis.barometre", "--index", "--emotion", a.emotion]
        if a.nrows:
            cmd += ["--nrows", str(a.nrows)]
        subprocess.run(cmd, check=True)


if __name__ == "__main__":
    main()
