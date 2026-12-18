# FIMAT Service — contexte du projet

Ce dépôt reprend un travail commencé dans Claude (conversation + canevas Design) : l'identité visuelle de **FIMAT Service**, une entreprise de nettoyage, puis la maquette de son site web. Le travail se poursuit ici pour construire le vrai site et le mettre en ligne à une adresse parlante (nom de domaine à fournir par le client).

Lire ce fichier en entier avant de toucher au code. Les détails sont dans `docs/`.

## Avec qui on travaille

- Le porteur du projet s'appelle **Leclerc**. Il prépare l'identité et le site de FIMAT Service.
- **Toujours répondre en français.** Ses messages sont courts, tapés vite, avec des fautes de frappe : interpréter l'intention, ne pas demander de reformuler.
- Il juge sur pièces : il veut voir un rendu, puis il oriente (« continue », « non », « bon début, innove encore »). Montrer tôt, itérer vite.
- Ce qu'il demande pour la marque : **sérénité, propreté, excellence, minutie dans les détails ; simple, innovant, classe, luxueux**.
- Ce qu'il demande pour le site : une page **moderne, inventive, « d'expert en design web », avec du motion design**, qui **ne ressemble pas** à son site de référence (https://unicmultiservices.fr/, à utiliser pour le contenu et la structure, pas pour le style).

## Ce qui est décidé (ne pas rouvrir sans qu'il le demande)

| Sujet | Décision |
|---|---|
| Nom | **FIMAT Service** |
| Signature | **« La propreté de vos espaces, notre signature d'excellence. »** |
| Logo | Proposition **I-3** : ville + maison, pulvérisateur bien visible posé dans la ville, jet doré en arc par-dessus les toits qui entoure le nom |
| Texte du logo | « FIMAT » en Montserrat ExtraBold Italique, bleu marine ; « Service » en Bold Italique, or |
| Mention des activités | **Aucune** (17 décembre 2026) : le logo d'origine, sans la ligne « Nettoyage · Import-Export », redevient la version officielle. La version avec mention (voie 1, retenue du 10 au 17 décembre) est archivée dans `brand/archive/` |
| Logo import-export | Déclinaison du logo pour l'import-export (18 décembre 2026) : texte **FIMAT Service** inchangé, globe, porte-conteneurs et avion à la place de la ville et du pulvérisateur, même arc et mêmes couleurs ; papier à en-tête sobre clair et sombre dans `brand/papeterie/`. Le même travail est prévu pour le nettoyage |
| Signature dans le logo | Une seule ligne, le long du contour **en haut et à droite** ; chaque grand format existe **avec et sans** signature |
| Couleurs et police | Voir tableau ci-dessous |
| Prestations du site | Les cinq de la classe 37 (liste ci-dessous) |
| Direction de la page d'accueil | **Proposition C « la vitre », version 2**, responsive |

Pistes **rejetées** : logo minimal / monogramme, piste Art déco, bouclier (proposition E), police manuscrite pour « Service », signature sur deux lignes en bas à droite, maquette A du site (trop proche de la référence), maquette B éditoriale ivoire (« pas bonne »).

### Couleurs

| Nom | Hex | Usage |
|---|---|---|
| Bleu Marine | `#12306B` | couleur principale, textes, fonds |
| Marine profond | `#0B1F4D` | fonds sombres, pied de page |
| Bleu Royal | `#1D4FB3` | liens, surtitres, accents |
| Bleu Goutte | `#3B8FE0` | accent clair, halos |
| Azur clair | `#DCEEFB` | fonds doux |
| Or | `#D9A21B` | filets, accents (dégradé `#F3CF6B → #D49A17 → #F0C24F` dans le logo complet) |
| Or clair | `#F0C24F` | boutons, texte or sur fond sombre |
| Or profond | `#96690B` | texte or sur fond blanc (petit corps) |
| Or texte large | `#B07D12` | grands titres or sur fond blanc |
| Texte secondaire | `#4A5A78` | paragraphes gris-bleu |

Police unique : **Montserrat** (Google Fonts, licence OFL). 800 italique pour le nom et les titres, 700 italique pour « Service » et la signature, 400/500 pour le texte courant.

### Les cinq prestations (classe 37)

1. Bureaux et locaux professionnels
2. Bâtiments et copropriétés
3. Vitres et surfaces
4. Maisons et appartements
5. Après travaux et fin de chantier

Clients visés : bureaux et entreprises, syndics et copropriétés, particuliers, hôtels et commerces, résidences haut de gamme.

## Ce que contient le dépôt

```
CLAUDE.md                      ce fichier
docs/charte-graphique.md       logo, versions, couleurs, typographie, géométrie du logo, fichiers
docs/site-web.md               plan du site, page d'accueil section par section, animations, règles responsive, notes techniques
docs/historique.md             déroulé des décisions et des retours du client
docs/a-fournir.md              informations que le client doit encore donner
site/index.html                PROTOTYPE autonome de la page d'accueil (s'ouvre directement dans un navigateur)
site/assets/                   favicon et logos utiles au site
brand/export/                  tous les fichiers du logo : SVG, PNG, JPG (voir LISEZ-MOI.txt)
brand/archive/                 version abandonnée avec la mention « Nettoyage · Import-Export »
design-source/logo-charte/     sources du canevas « Logo & charte » + build_export.py (génère brand/export)
design-source/site-web/        sources du canevas « Site web » (project/) + scripts de construction (build/)
apercu/                        captures du rendu validé en local (ordinateur et téléphone)
```

## État du site

- `site/index.html` est la maquette **C version 2** sortie de son canevas : un seul fichier HTML, CSS dans `<style>`, logique dans une classe `Component`, plus un **petit moteur de gabarit** en fin de fichier qui remplace les `{{trous}}` et relance le rendu à chaque `setState`. C'est un prototype fidèle au rendu, pas une base de code définitive.
- Il est **généré** : `python3 design-source/site-web/build/make_site.py`. Tant que la base n'est pas refondue, modifier le gabarit `design-source/site-web/build/C2.template.html` puis régénérer, plutôt que d'éditer `site/index.html` à la main.
- Rien n'est branché : le formulaire n'envoie rien, les boutons téléphone / WhatsApp pointent sur `#devis`, les mentions légales n'existent pas.
- Tout ce qui est **entre crochets** (`[Téléphone]`, `[Ville et alentours]`, `[délai]`…) attend une information du client. Ne jamais inventer ces données, ni chiffres, ni avis clients.
- Les textes sont des propositions **non validées** par le client. Les quatre « points de contrôle » de la tuile Contrôle qualité sont un exemple rédigé par Claude.
- La ville illustrée du premier écran tient lieu de photos (aucune photo fournie).

## Prochaines étapes probables

0. Import-export : le logo n'en parle plus (décision du 17 décembre). Reste à savoir avec Leclerc si l'activité doit apparaître ailleurs (site, documents).

1. Confirmer avec Leclerc l'hébergement et l'adresse voulue (c'est la raison de la bascule : « un lien plus parlant »).
2. Choisir la base technique avec lui (site statique simple, ou générateur type Astro / Vite) et y refondre le prototype proprement : HTML sémantique, CSS et JS séparés, sans le moteur de gabarit.
3. Héberger Montserrat en local plutôt que via Google Fonts (les fichiers sont dans `design-source/logo-charte/fonts/`).
4. Compléter les informations de `docs/a-fournir.md`, puis brancher le formulaire de devis.
5. Décliner les autres pages du plan (`docs/site-web.md`) : d'abord une page prestation type et la page devis, dans le même esprit que l'accueil.
6. Mentions légales, confidentialité, référencement (titres, descriptions, données structurées d'entreprise locale), performances.

## Ce qui a été vérifié, et ce qui ne l'a pas été

- Vérifié : rendu et interactions du prototype dans Chrome (Playwright), à 360, 390, 820, 1000 et 1440 px de large ; essuyage de la vitre jusqu'à 100 %, bouton « Réembuer », galerie figée sur ordinateur, galerie à glisser sur téléphone, choix du formulaire, absence d'erreur JavaScript.
- **Non vérifié** : Safari et Firefox, un vrai téléphone, le comportement dans le canevas Design publié, l'accessibilité au lecteur d'écran, les performances.
- Les apparitions au défilement utilisent `animation-timeline: view()` sous `@supports` : sans prise en charge, le contenu reste simplement visible.

## Liens

- Canevas « Site web » (public, c'est le lien partagé par le client) : https://claude.ai/artifact/CQEDqJCghLiov2mz6VGoSf — page d'accueil : `#artboard-AccueilC2`, version téléphone : `#play-AccueilC2Mobile`
- Canevas « Logo & charte graphique » : https://claude.ai/artifact/Fk9w5gQ5f89sgDfutrmxmp

## Règles de travail dans ce dépôt

- Français pour tout ce que le client lit (réponses, textes du site, messages de commit lisibles).
- Pas d'émoji ni de caractère décoratif dans l'interface : icônes en SVG au trait.
- Contrastes : texte 4,5:1 minimum (3:1 pour les grands titres). L'or `#D9A21B` ne passe pas en texte sur blanc : utiliser `#96690B` ou `#B07D12`.
- Respecter `prefers-reduced-motion` (déjà en place dans le prototype).
- Cibles tactiles de 44 px minimum.
- Montrer un rendu (capture ordinateur + téléphone) avant d'annoncer qu'une étape est finie.
