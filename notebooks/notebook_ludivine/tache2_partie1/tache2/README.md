# Tâche 2 — Partie 1 : table d'analyse et verdict « thème ou parlement ? »

À copier à la racine du dépôt de Jérôme (à côté de `src/` et `analysis/`). Aucun de ses
fichiers n'est modifié : ce module importe `src/config.py`, `src/load.py` et `src/themes.py`.
Dépendances : pandas et numpy uniquement (pytest pour les tests).

## Lancer

```bash
export HICK_DATA=~/Desktop/Hackathon        # dossier avec les CSV et dictionnaire_thematiques_parlement.xlsx
python -m pytest tache2/tests -q            # 5 tests d'exactitude sur données simulées (~10 s)
python -m tache2.run_verdict --files sample=$HICK_DATA/sample_x_test.csv --n-boot 50   # essai (~1 min)
python -m tache2.run_verdict                # corpus complet train + test, proxy NRC
python -m tache2.run_verdict --predictions train=preds_train.csv test=preds_test.csv   # scores tâche 1
python -m tache2.run_verdict --italia       # ajoute l'Italie (hors distribution)
```

Sorties dans `outputs/tache2/` : uniquement des agrégats, sauf `analysis_table.csv.gz`
(une ligne par discours, sans texte) qui reste en local et ne se versionne pas.

## Ce que fait chaque fichier

| Fichier | Rôle |
| --- | --- |
| `table.py` | Empile train + test (+ Italie), ajoute année/mois, thèmes (dictionnaire officiel), longueur, doublons, mesure d'émotion. Supprime le texte. Journal d'attrition. |
| `decomposition.py` | Shapley R² exact sur 5 blocs (thème, année, parlement, thème × parlement, décile de longueur), bootstrap par blocs, écarts à thème égal. |
| `run_verdict.py` | Lance tout et écrit les CSV. |
| `tests/` | Vérifie l'exactitude contre une OLS directe, l'absence de faux verdict sur du bruit, la récupération d'effets simulés. |

## Choix de méthode (à reprendre dans le paper)

1. **Calcul exact par cellules.** Les régresseurs sont constants dans une cellule
   (thème, année, parlement, décile de longueur). L'OLS sur les discours équivaut donc à une
   WLS sur les moyennes de cellule, poids = effectifs. C'est exact, sans échantillonnage,
   et des milliers de fois plus rapide (testé à 1e-10 près).
2. **R² ajusté.** Chaque somme des carrés expliquée est corrigée de rang × σ². Sans cela,
   le bloc thème × parlement (le plus de paramètres) absorbe du bruit et le verdict
   penche mécaniquement vers « institutionnel ».
3. **Bootstrap par blocs parlement × mois**, stratifié par parlement, avec correction du
   biais. Les discours d'un même mois sont corrélés.
4. **Règle de verdict.** On conclut « institutionnel » si P(part institutionnelle > part globale)
   ≥ 0,95 sur le bootstrap, « global » si ≤ 0,05, sinon « non tranché ». Si l'IC du R²
   contient 0, on conclut « aucun effet détectable ».
5. **Filtres.** On écarte les discours de moins de 5 mots et les doublons courts (< 20 mots,
   2e occurrence et suivantes dans le même parlement). Par défaut, on ne garde que les
   discours avec un thème, sur la fenêtre 2007–2019.
6. **Proxy NRC.** Les discours sans aucun mot du lexique (score par défaut 0,5) passent à NaN.

## Limites connues

- Le proxy NRC n'est pas la cible : il faut basculer sur les scores de la tâche 1 dès qu'ils existent.
- Sur l'échantillon de 10 000 lignes, il n'y a que 1,3 discours par cellule : le résultat
  est indicatif et un avertissement est écrit dans `B0_meta_*.json`.
- Les parts de Shapley de l'interaction thème × parlement incluent sa part partagée avec
  les effets principaux, répartie équitablement par Shapley.
