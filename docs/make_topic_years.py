"""
Fièvre par thème, par parlement et par année, pour le site (Groupe 58, Hi!ckathon #7, LGPL v3).

À lancer sur le PC, depuis le dossier docs :

    python make_topic_years.py

(les chemins par défaut pointent vers les fichiers du dossier Hi!ckathon ; sinon utilisez
 --x, --pred, --dict, --code)

Sortie : data/topic_year.js, lu automatiquement par index.html.
Méthode identique au thermomètre de l'article :
  fièvre = (z(arousal) - z(valence)) / sqrt(2), z calculé sur tous les discours,
  puis relative à la moyenne de chaque parlement ; thème dominant avec src/themes.py.
"""
import argparse
import json
import os
import sys

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

NAMES = [("econom", "Economy & jobs"), ("financ", "Public finances"), ("retrait", "Pensions & welfare"),
         ("immigr", "Immigration & asylum"), ("europ", "Europe & sovereignty"), ("climat", "Climate & energy"),
         ("sant", "Health & pandemic"), ("institution", "Institutions & democracy"),
         ("international", "Foreign affairs & defence"), ("numer", "Digital & AI")]


def english(slug):
    for key, name in NAMES:
        if key in slug:
            return name
    return slug


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--x", default=os.path.join(ROOT, "notebook", "x_test_final.csv"))
    ap.add_argument("--pred", default=os.path.join(ROOT, "visualisation", "submission_V10.csv"))
    ap.add_argument("--dict", default=os.path.join(ROOT, "documentation", "dictionnaire_thematiques_parlement.xlsx"))
    ap.add_argument("--code", default=os.path.join(ROOT, "visualisation", "hickathon"))
    ap.add_argument("--out", default=os.path.join(HERE, "data", "topic_year.js"))
    a = ap.parse_args()

    sys.path.insert(0, a.code)
    from src.themes import load_dictionary, tag_themes  # code de l'équipe

    pred = pd.read_csv(a.pred).rename(columns={"valence_chunks_weighted_mean": "v", "arousal_chunks_weighted_mean": "a"})
    dico = load_dictionary(a.dict)
    parts = []
    for chunk in pd.read_csv(a.x, usecols=["id", "source", "date", "clean_text"], chunksize=40000):
        d = chunk.merge(pred[["id", "v", "a"]], on="id")
        if d.empty:
            continue
        d["year"] = pd.to_numeric(d["date"].astype(str).str[:4], errors="coerce")
        d["topic"] = tag_themes(d["clean_text"], dico)["main_theme"].map(lambda s: "none" if s == "none" else english(s))
        parts.append(d[["source", "year", "topic", "v", "a"]])
        print(f"  {sum(len(p) for p in parts):,} discours", end="\r")
    d = pd.concat(parts).dropna(subset=["year"])
    print()
    z = lambda s: (s - s.mean()) / s.std()
    d["fever"] = (z(d["a"]) - z(d["v"])) / np.sqrt(2)
    d["fever"] -= d.groupby("source")["fever"].transform("mean")
    d = d[d["topic"] != "none"]
    g = d.groupby(["source", "topic", "year"])["fever"].agg(["mean", "size"]).reset_index()
    rows = [[r.source, r.topic, int(r.year), round(float(r["mean"]), 4), int(r["size"])] for _, r in g.iterrows()]
    os.makedirs(os.path.dirname(a.out), exist_ok=True)
    with open(a.out, "w", encoding="utf-8") as f:
        f.write("window.TOPIC_YEAR=" + json.dumps(rows, ensure_ascii=False) + ";\n")
    print(f"OK -> {a.out} ({len(rows)} cases parlement x thème x année, {len(d):,} discours avec thème)")


if __name__ == "__main__":
    main()
