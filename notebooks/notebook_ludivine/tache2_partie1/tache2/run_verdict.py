"""
Tâche 2 — Lancement : table d'analyse + verdict + écarts entre parlements.

Exemples
    # test rapide sur l'échantillon de 10 000 lignes (proxy NRC)
    python -m tache2.run_verdict --files sample=$HICK_DATA/sample_x_test.csv --n-boot 50

    # corpus complet (train + test), proxy NRC en attendant la tâche 1
    python -m tache2.run_verdict

    # avec les scores de la tâche 1
    python -m tache2.run_verdict --predictions train=preds_train.csv test=preds_test.csv

Sorties (outputs/tache2/, statistiques agrégées uniquement, aucun texte) :
    analysis_table.csv.gz        table sans texte (à garder en local, ne pas versionner)
    filter_log.csv, coverage.csv attrition et effectifs parlement x année
    B0_verdict_<emo>.csv         parts de Shapley + IC bootstrap ; B0_meta_<emo>.json
    B0_france_<emo>.csv          même décomposition, Assemblée vs Sénat seulement
    gaps_<emo>.csv               écarts à l'Assemblée, bruts et à thème/année/longueur égaux
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import pandas as pd

from src import config as C
from tache2.decomposition import parliament_gaps, variance_verdict
from tache2.table import DEFAULT_FILES, build_analysis_table, coverage, filter_log


def _kv(items):
    return {k: Path(v).expanduser() for k, v in (i.split("=", 1) for i in items)} if items else None


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--files", nargs="*", help="nom=chemin ; défaut : train, test (+ italia si --italia)")
    ap.add_argument("--italia", action="store_true", help="inclure le parlement italien (hors distribution)")
    ap.add_argument("--predictions", nargs="*", help="nom=chemin des CSV id,valence,arousal de la tâche 1")
    ap.add_argument("--nrows", type=int, default=None)
    ap.add_argument("--n-boot", type=int, default=200)
    ap.add_argument("--min-words", type=int, default=5)
    ap.add_argument("--all-themes", action="store_true", help="garder les discours sans thème ('none')")
    ap.add_argument("--window", nargs=2, type=int, default=[2007, 2019])
    ap.add_argument("--out", default=str(C.OUT_DIR / "tache2"))
    a = ap.parse_args(argv)

    files = _kv(a.files) or {k: v for k, v in DEFAULT_FILES.items() if a.italia or k != "italia"}
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)

    df = build_analysis_table(files, a.nrows, _kv(a.predictions), min_words=a.min_words)
    df.to_csv(out / "analysis_table.csv.gz", index=False)
    fl, cov = filter_log(df), coverage(df, tuple(a.window))
    fl.to_csv(out / "filter_log.csv")
    cov.to_csv(out / "coverage.csv")
    pd.set_option("display.width", 200)
    print("\n=== Attrition ===\n", fl)
    print(f"\n=== Effectifs gardés {a.window[0]}–{a.window[1]} ===\n", cov)

    kw = dict(window=tuple(a.window), themed_only=not a.all_themes)
    for emo in ("emo_valence", "emo_arousal"):
        tab, meta = variance_verdict(df, emo, n_boot=a.n_boot, **kw)
        tab.to_csv(out / f"B0_verdict_{emo}.csv")
        (out / f"B0_meta_{emo}.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False, default=str))
        print(f"\n=== B0 {emo} ({df['emo_source'].iat[0]}) ===\n", tab.round(4), "\n", meta)

        fr = [s for s in ("assemblee", "senat") if s in set(df[C.SOURCE_COL])]
        if len(fr) == 2:
            tfr, mfr = variance_verdict(df, emo, n_boot=a.n_boot, sources=fr, **kw)
            tfr.to_csv(out / f"B0_france_{emo}.csv")
            print(f"\n--- Assemblée vs Sénat ---\n", tfr.round(4), "\n", mfr["verdict"])

        if "assemblee" in set(df[C.SOURCE_COL]):
            gaps = parliament_gaps(df, emo, n_boot=a.n_boot, **kw)
            gaps.to_csv(out / f"gaps_{emo}.csv")
            print(f"\n--- Écarts à l'Assemblée ---\n", gaps.round(4))


if __name__ == "__main__":
    main()
