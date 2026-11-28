# Baromètre comparatif des parlements — Hi!ckathon #7

> The present code is developed during a contest called « HI!CKATHON » organized at the request of
> HEC Paris and Institut Polytechnique de Paris, in the context of the Hi ! PARIS Center.
> Licence : LGPL v3. Dépôt officiel de l'événement : *(mettre le lien du GitHub Hi!ckathon #7)*

**Problématique :** la montée de l'émotionnalité dans les débats parlementaires est-elle un phénomène
global, lié à des thèmes universels (économie, climat, migration), ou dépend-elle avant tout de la
culture institutionnelle de chaque parlement ?

1. **Convergence thématique** : sur un même thème, l'émotion monte-t-elle partout ou les trajectoires divergent-elles ?
2. **Chocs communs** : face aux mêmes crises (2008, 2015, COVID, Ukraine), les parlements réagissent-ils ensemble ?
3. **Signatures rhétoriques** : les parlements les plus émotionnels utilisent-ils les mêmes leviers lexicaux,
   et quelle part des écarts tient aux conventions de transcription ?

## Données
Placer les fichiers du concours dans un dossier (ex. `~/Desktop/Hackathon`) et le désigner avec
`HICK_DATA`, ou les copier dans `data/` : `x_train_final.csv`, `x_test_final.csv`, `x_Italia.csv`,
`y_test_zero.csv`, `dictionnaire_thematiques_parlement.xlsx`. Ces fichiers ne sont jamais versionnés.

## Méthode (pas de cibles d'entraînement → indice non supervisé)
Le score du lexique NRC (`nrc_V_mean`, `nrc_A_mean`) est très bruité pour les discours courts. Notre
classe `EmotionIndex` (`src/unsupervised.py`) le corrige sans étiquettes :
1. deux « vues » apprennent à le prédire **sans utiliser le lexique** (supervision distante, hors-fold) :
   TF-IDF du texte original (document + morceaux) → Ridge, et gradient boosting sur les autres mesures ;
2. modèle de bruit par méthode des moments : E[(lexique − prior)²] = a + b·s² ;
3. combinaison bayésienne pondérée par la précision : w = a / (a + b·s²).

## Utilisation
```bash
pip install -r requirements.txt
export HICK_DATA=~/Desktop/Hackathon          # dossier contenant les fichiers du concours

python main.py fit --nrows 20000              # test rapide de bout en bout (~5 min)
python main.py fit                            # entraînement complet + 3 soumissions (outputs/)
python main.py predict sample_x_test.csv      # VÉRIFICATION DU CODE : inférence sur 10 000 lignes
python main.py analyze                        # résultats de la problématique (outputs/B*.csv)
python main.py analyze --emotion arousal
python -m src.export_web                      # données de la page web (docs/data/)
```
**Soumission principale** : `outputs/submission_C_multiview.csv` (références : `_B_text_only`, `_A_lexicon`).
Le modèle entraîné est sauvegardé dans `outputs/emotion_index_model.joblib` (non versionné : à garder
sur la machine utilisée le jour de la vérification ; sinon `predict` en réentraîne un petit automatiquement).

## Structure
```
src/config.py     chemins, cibles, graine
src/load.py       chargement (float32), ajout id/source manquants (Italie)
src/themes.py     étiquetage des 10 thèmes (dictionnaire FR/EN/IT, acronymes sensibles à la casse)
src/unsupervised.py classe EmotionIndex : fit / predict / save / load, fichiers de soumission
src/features.py   features de contexte + TF-IDF→Ridge (document et morceaux)
src/adversarial.py validation adversariale train vs test
src/export_web.py  export du modèle TF-IDF+Ridge en JSON pour le Fièvre-mètre
analysis/advanced.py indice d'émotion excédentaire (EEI), décomposition composition/intra-thème,
                   rupture structurelle avec test par permutation, intervalles conformes par parlement
docs/             page GitHub Pages + Fièvre-mètre (scoring 100 % navigateur, identique à sklearn)
analysis/barometre.py B0–B3 : réponse à la problématique (Shapley R², tendances par thème, chocs, leviers)
analysis/fever.py R1 tendance, R2 écarts entre parlements avant/après contrôles (OLS HC1), R3 tendances par thème
```

## Choix méthodologiques (pour l'article)
- **Aucun modèle pré-entraîné, aucun AutoML** : TF-IDF + Ridge appris sur nos données, puis gradient boosting.
- **Représentation alignée sur la cible** : la cible est une moyenne pondérée d'émotions par morceaux ;
  `ChunkRidge` moyenne les vecteurs TF-IDF des morceaux avec les mêmes poids, donc le modèle linéaire
  a exactement la structure de la cible (régression multi-instances).
- **Frugalité** : entraînement sur CPU, données en float32.
- **Biais identifiés** : les « ! » quasi absents des comptes rendus UK/US (convention de transcription) ;
  features calculées sur une traduction anglaise ; périodes non communes (UK ≤ 2019, Assemblée ≥ 2007) ;
  discours très courts côté français ; environ 70 % des discours ne contiennent aucun terme du dictionnaire.
