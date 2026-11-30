# FIMAT Service

Identité visuelle et site web de FIMAT Service, entreprise de nettoyage.

- **Voir la page d'accueil** : ouvrir `site/index.html` dans un navigateur.
- **Comprendre le projet** : lire `CLAUDE.md`, puis `docs/`.
- **Fichiers du logo** : `brand/export/` (voir `LISEZ-MOI.txt`).

## Régénérer

```bash
# prototype du site, à partir du gabarit de la maquette
python3 design-source/site-web/build/make_site.py

# fichiers du logo (demande fonttools, uharfbuzz, Pillow et rsvg-convert)
python3 design-source/logo-charte/build_export.py brand/export
```

La police Montserrat (licence OFL, texte dans `design-source/logo-charte/fonts/OFL.txt`) est fournie avec les sources du logo.
