# Parliament Fever Barometer — Group 58, Hi!ckathon #7 (AI & Democracy)

Web platform for our Hi!ckathon #7 project: *is the rise of emotion in parliament a global wave
carried by shared themes, or does each chamber run its own temperature?*

> The present code is developed during a contest called « HI!CKATHON » organized at the request of
> HEC Paris and Institut Polytechnique de Paris, in the context of the Hi ! PARIS Center. Licence LGPL v3.
> Official repository: *(add the Hi!ckathon #7 GitHub link)*

---

## Guide (FR)

Le site est **un seul fichier `index.html`** + le dossier `figures/` (vos graphiques originaux).
Il fonctionne en ouvrant simplement `index.html`, sans serveur.

### Ce qu'il faut compléter (≈ 10 min)
1. **Infos d'équipe** : dans `index.html`, bloc `EDIT THIS BLOCK WITH YOUR TEAM DETAILS`
   → membres, score leaderboard, liens (paper, White Book, vidéo, code).
2. **Vérifier les chiffres** : toutes les valeurs affichées sont dans le bloc
   `<script type="application/json" id="results">` en bas de `index.html`.
   Elles ont été **relevées à la lecture de vos figures** (`visualisation/*.png`), donc à ±0,01 près.
   Si vous avez les valeurs exactes (sorties de vos régressions), remplacez-les : tous les
   graphiques, titres, chiffres clés et conclusions se recalculent automatiquement.
3. **Méthode** : vérifier que les 5 étapes (commentaire `<!-- EDIT -->`) décrivent bien votre modèle final.

### Mettre en ligne sur GitHub Pages (≈ 10 min)
- Si tout le projet est sur GitHub : *Settings → Pages → Deploy from a branch → `main` / `/docs`*.
- Sinon : nouveau repo **public**, uploadez `index.html`, `README.md` et le dossier `figures/`,
  puis *Settings → Pages → `main` / `(root)`*.
- Le lien `https://<user>.github.io/<repo>/` est prêt en 1–2 min → à soumettre sur HFactory avant **dimanche 16h**.

### Checklist
- [ ] Membres, score, liens remplis
- [ ] Chiffres vérifiés / remplacés par les valeurs exactes
- [ ] Site testé sur téléphone
- [ ] Lien soumis sur HFactory (« Hickathon #7 – Final Sprint »)

Les anciens fichiers `data/` et `make_site_data.py` (première version du site) ne sont plus utilisés : vous pouvez les supprimer.
