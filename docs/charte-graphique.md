# Charte graphique FIMAT Service

La charte complète, mise en page, est dans `design-source/logo-charte/project/Charte.dc.html` (dix sections : sens du logo, huit versions, règles d'usage, couleurs, typographie, douze pictogrammes au trait, e-mail et réseaux sociaux, papeterie, véhicule et polo, goodies). Ce document en résume l'essentiel utile au code.

## Le logo retenu (proposition I-3)

- Une ville stylisée et une maison au premier plan, avec une fenêtre dorée.
- Un pulvérisateur bien visible, debout dans la ville, à droite.
- Un jet doré qui part du pulvérisateur, passe en arc au-dessus des toits et redescend en entourant le nom ; un second trait bleu souligne le bas.
- « FIMAT » en Montserrat ExtraBold Italique (bleu marine), « Service » en Montserrat Bold Italique (or).
- Signature « La propreté de vos espaces, notre signature d'excellence. » sur **une seule ligne**, posée sur le contour en haut et à droite du logo. Dans la version horizontale, elle est en ligne droite sous le logo.

Idées portées par le dessin : les lieux entretenus (bureaux, immeubles, maisons), l'outil du métier montré sans détour, le geste de nettoyage qui enveloppe et protège, l'or pour l'excellence.

## Mention des deux activités (abandonnée)

**Le 17 décembre 2026, le client a demandé de revenir au logo sans la mention : c'est la version en cours dans `brand/export/`.** Pour mémoire, le 10 décembre il avait choisi la « voie 1 » parmi trois propositions (`design-source/logo-charte/project/Proposition7.dc.html`) : le dessin reste identique, une ligne **NETTOYAGE · IMPORT-EXPORT** s'ajoute sous le nom (Montserrat Bold droit, corps 15,5 dans le repère du logo, interlettrage 0,19 em, centrée en x = 280, ligne de base y = 322). Dans la bannière avec signature, la mention passe sous la phrase, à droite. Les pictogrammes, icônes d'application et miniatures n'ont pas de mention. En dessous d'environ 250 px de large, la mention devient difficile à lire : préférer alors le pictogramme.

`build_export.py` produit la version sans mention ; `--avec-mention` redonne la version avec mention (archivée dans `brand/archive/export-v2-nettoyage-import-export/`).

## Fichiers (`brand/export/`)

Trois formats aux mêmes noms : `SVG/` (vectoriel, textes convertis en tracés), `PNG/` (fond transparent), `JPG/` (fond plein). Détail dans `brand/export/LISEZ-MOI.txt`.

| Fichier | Quand l'utiliser |
|---|---|
| `logo/01_logo-complet_*` | fond blanc ou clair |
| `logo/02_logo-horizontal_*` | bandeau, en-tête étroit |
| `logo/03_logo-simplifie-2-couleurs_*` | très petit format, broderie |
| `logo/04_logo-fond-sombre-blanc-or_*` | fond sombre ou photo |
| `logo/05_logo-monochrome-marine_*`, `06_logo-monochrome-blanc_*` | une seule encre (tampon) |
| `logo/07_pictogramme`, `08_pictogramme-simplifie` | symbole seul |
| `icones-app/` | icône 1024, 512, 192, 64 px ; miniatures 32 et 16 px |
| `reseaux-sociaux/` | profil 1080, bannière 1500 × 500, publication 1080 |
| `email/` | logos pour signature d'e-mail |
| `pictogrammes/` | 12 pictogrammes au trait (bureaux, copropriétés, particuliers, hôtels, commerces, résidences, nettoyage, qualité, téléphone, e-mail, adresse, site web) |

Chaque grand format existe en `_avec-signature` et `_sans-signature`. Prendre « sans » dès que la phrase deviendrait trop petite pour être lue.

## Déclinaison import-export (18 décembre 2026)

Logo **FIMAT Service, version import-export** : même arc doré, même texte « FIMAT Service », même police et mêmes couleurs que le logo de nettoyage ; seul le dessin change, le globe, le porte-conteneurs et l'avion (au bout de l'arc) remplaçant la ville et le pulvérisateur. Le texte « Import · Export » a été retiré à la demande du client (le dessin suffit). Version sobre, sans étoiles. Fichiers : `brand/export/*/logo-import-export/` (horizontal et pictogramme, fond clair et fond sombre) ; code : `pic_ie()` et `horizontal_ie()` dans `build_export.py`.

Papier à en-tête A4 sobre, en deux versions (page blanche dans les deux cas ; la version « sombre » a un en-tête bleu, blanc et or : un panneau bleu marine uni à gauche (environ 60 % de la largeur, bord en biais) avec le logo pour fond sombre, deux bandes en biais or et bleu royal, puis du blanc à droite avec les coordonnées et un filet doré. Pas de dégradé, pas d'aplat sur toute la largeur (demande du client)) : logo à gauche, coordonnées à droite, filet doré, bloc références / destinataire / date, textes sur fond blanc en noir (`#111111`), pied de page avec SIRET, TVA intracommunautaire, EORI et RCS (à compléter). Fichiers : `brand/papeterie/` (PDF, PNG, et modèles Word `FIMAT_modele-courrier_clair.docx` / `_sombre.docx`) ; sources : `design-source/logo-charte/build_entete.py` (HTML, PDF, images d'en-tête) puis `build_word.js` (Word : l'en-tête est une image posée derrière le texte en pleine largeur, le pied de page et le corps sont du texte modifiable, police Montserrat).

Prévu ensuite : le même papier à en-tête pour l'activité de nettoyage.

## Couleurs

| Nom | Hex |
|---|---|
| Bleu Marine | `#12306B` |
| Marine profond | `#0B1F4D` |
| Bleu Royal | `#1D4FB3` |
| Bleu Goutte | `#3B8FE0` |
| Azur clair | `#DCEEFB` |
| Or | `#D9A21B` (dégradé du logo complet : `#F3CF6B → #D49A17 → #F0C24F`) |
| Or clair | `#F0C24F` |
| Or profond (texte sur blanc) | `#96690B` |
| Or pour grands titres sur blanc | `#B07D12` |
| Texte secondaire | `#4A5A78` |

## Typographie

Montserrat, licence OFL. ExtraBold Italique (800) : nom et titres. Bold Italique (700) : « Service », signature. Regular / Medium : texte courant.

## Géométrie du logo (coordonnées maîtresses)

Ces tracés sont la référence, repris à l'identique dans les exports, la charte et le site.

```
JET (arc doré complet)
  M354 15C300 -22 150 -20 74 78C10 176 118 284 300 276C390 272 452 250 492 212C442 242 382 258 300 260C150 264 44 190 86 92C118 18 300 -6 354 23Z
SOULIGNÉ BLEU
  M210 284C320 292 430 270 496 222C430 282 320 304 210 284Z
ARC COURT (pictogramme)
  M354 15C300 -22 190 -26 132 112C190 -2 300 -6 354 23Z

Ville : groupe transform="translate(78 -30)"
  rectangles (x, y, largeur, hauteur) : (112,78,26,70) (142,54,30,94) (176,66,24,82) (204,90,22,58)
  toit de la maison : M104 138L180 90L256 138, trait de 9
Pulvérisateur : transform="translate(352 15) scale(.68) translate(-412 -80)"
Texte : FIMAT x=140 y=192, corps 84, textLength 280 ; Service x=280 y=240, corps 40, centré
Signature : sur l'arc M90.9 49.5A237 149 0 0 1 504.7 190.8, corps 18.08, 700 italique, interlettrage .2px

viewBox avec signature : 40 -46 512 362        sans signature : 40 -30 480 340
```

Dans le site, le symbole est défini une fois (`<g id="cps">` dans `site/index.html`) et réutilisé avec `<use>` ; il prend la couleur du texte (`currentColor`) pour la ville et le pulvérisateur, l'or clair pour le jet.

## Régénérer les exports

`design-source/logo-charte/build_export.py` produit tout `brand/export/` : `python3 build_export.py <dossier_de_sortie>`.

Dépendances : Python, `fontTools` (instanciation de la police variable), `uharfbuzz` (mise en forme du texte puis conversion en tracés), `rsvg-convert` (SVG vers PNG), `Pillow` (JPG), et les deux fichiers de police Montserrat variable (fournis).

Fonctions utiles : `logo_full(with_slogan)`, `logo_simple(col, acc, with_slogan)`, `horizontal(with_slogan)`, `pic`, `pic_simple`, `icon`, `favicon`, `banner(with_slogan)`, `post(with_slogan)`. La signature courbe est posée par `text_on_arc_cw` sur l'ellipse `TOP = (285, 135, 237, 149)`, de -145° à 15°.

Sans argument, le script écrit dans `brand/export/`. Les deux fichiers de police sont dans `design-source/logo-charte/fonts/` (autre dossier possible avec la variable `MONTSERRAT_DIR`).

À savoir : `LISEZ-MOI.txt` n'est pas produit par le script ; ne pas vider `brand/export/` sans le conserver.
