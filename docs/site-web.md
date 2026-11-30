# Site web FIMAT Service

## Objectif

Un site vitrine qui donne confiance et fait demander un devis. Inspiration de contenu : https://unicmultiservices.fr/ et les grands noms du secteur (Onet, GSF, Atalian en France ; Molly Maid à l'étranger). Le style, lui, doit s'en écarter nettement.

## Plan du site

| Page | Rôle |
|---|---|
| Accueil | promesse, cinq prestations, méthode, engagements, questions fréquentes, devis |
| Cinq pages prestation | une par prestation de la classe 37 (bureaux et locaux professionnels ; bâtiments et copropriétés ; vitres et surfaces ; maisons et appartements ; après travaux et fin de chantier) |
| Secteurs | bureaux et entreprises, syndics et copropriétés, particuliers, hôtels et commerces, résidences haut de gamme |
| Nos engagements | qualité, contrôle, assurance, garantie |
| Réalisations | avant / après, références (quand il y aura des photos) |
| À propos | l'entreprise, l'équipe, la zone d'intervention |
| Devis | formulaire complet |
| Contact | coordonnées, horaires, plan |
| Mentions légales, confidentialité | obligations |

Seule la page d'accueil est maquettée. Étapes suivantes prévues : page prestation type, page devis, puis les textes.

## Page d'accueil : proposition C « la vitre », version 2

Idée : le premier écran est une **vitre embuée** devant une ville au lever du soleil. Un coup de raclette l'essuie au chargement ; le visiteur peut continuer à la souris ou au doigt. Il voit le métier avant de lire.

### Sections, dans l'ordre

1. **Menu** en verre dépoli, collé en haut. Il s'efface quand on descend, revient quand on remonte. Un filet doré indique l'avancement dans la page. Liens : Prestations, Méthode, Engagements, Questions, `[Téléphone]`, bouton « Devis gratuit ».
2. **Premier écran** (`#haut`) : ville illustrée en SVG (soleil, trois plans d'immeubles, maison, nuages qui dérivent, étoiles et fenêtres qui scintillent), couche de buée dessinée sur un `<canvas>`, panneau de verre bleu nuit avec le titre (la signature de marque, sur quatre lignes, les deux dernières en or, soulignées d'un trait doré qui se dessine), un paragraphe, deux boutons. À droite : compteur « Vitre nettoyée à N % » avec anneau, conseil « Essuyez la vitre… », bouton « Réembuer ». À 100 % : « Impeccable. C'est notre métier. »
3. **Bandeau défilant** : Bureaux, Copropriétés, Hôtels, Commerces, Résidences, Maisons, Appartements.
4. **Conviction** : « Un lieu propre ne se remarque pas. Un lieu impeccable, si. » Les mots s'allument au défilement. Sceau tournant « Minutie · Sérénité · Excellence ».
5. **Prestations** (`#prestations`) : cinq grandes cartes de couleur (numéro, pictogramme, titre, phrase, trois points, bouton « Demander un devis » qui présélectionne le besoin dans le formulaire). Compteur « 03 / 05 » et barre de progression.
6. **Méthode** (`#methode`) : La visite, Le devis, L'intervention, Le contrôle. Trait doré qui se dessine, cartes qui s'inversent au survol.
7. **Engagements** (`#engagements`) : bloc bleu nuit, tuiles en verre. Grande tuile « Contrôle qualité » avec une fiche dont les points se cochent en boucle ; tuiles Devis gratuit, Entreprise assurée, Garantie, En chiffres (à compléter). Halo doré qui suit la souris.
8. **Questions fréquentes** (`#questions`) : cinq questions en `<details>`, dont trois réponses à compléter.
9. **Devis** (`#devis`) : trois séries de choix à cliquer (Vous êtes / Votre besoin / La fréquence), récapitulatif en direct, nom, téléphone, bouton d'envoi.
10. **Pied de page** : logo, signature, prestations, zone d'intervention, contact, mentions ; grand « FIMAT » fantôme.
11. **Barre fixe sur téléphone** : Appeler, Devis gratuit, WhatsApp.

### Animations (inventaire)

| Effet | Technique |
|---|---|
| Buée essuyée automatiquement puis à la main | `<canvas>`, gomme en dégradé radial (`destination-out`), tracé de Bézier animé 1,5 s après 0,7 s d'attente |
| Compteur de propreté | la buée est réduite sur un canevas 48 × 28 hors écran, on moyenne l'alpha ; « propre » à partir de 90 % réellement dégagés |
| Profondeur de la ville | variables CSS `--mx`, `--my` posées au mouvement du pointeur, quatre plans `.p0` à `.p3` |
| Anneau « raclette » autour du curseur | élément `.sq` déplacé en `translate3d`, visible seulement sur la vitre, masqué en tactile |
| Titre ligne par ligne, reflet sur les boutons, trait doré | animations CSS |
| Apparitions au défilement, mots qui s'allument, trait de la méthode | `animation-timeline: view()` sous `@supports` |
| Galerie des prestations figée (ordinateur) | section rendue plus haute, bloc `position: sticky`, translation horizontale pilotée par la position de défilement |
| Galerie à glisser (téléphone) | défilement horizontal natif avec `scroll-snap` |
| Menu qui s'efface, filet d'avancement | boucle `requestAnimationFrame` |
| Halo des engagements, fiche qui se coche | élément suiveur + animation CSS en boucle |

### Règles responsive

La racine `.rt` est un conteneur (`container-type: inline-size`) : les seuils sont des `@container`, les tailles fluides en `cqw`.

| Largeur | Comportement |
|---|---|
| ≥ 1040 px | grille des engagements sur quatre colonnes |
| ≤ 1000 px | liens du menu masqués ; scène recadrée (soleil et immeubles dans la partie haute) ; compteur aligné à gauche |
| ≥ 700 px, hauteur d'écran ≤ 1500 px | galerie des prestations figée |
| < 700 px | galerie à glisser au doigt |
| ≤ 640 px | premier écran sur une hauteur d'écran ; panneau de titre allégé (un seul bouton) ; conseil et libellé « Réembuer » masqués ; étapes de la méthode en lignes compactes ; marges resserrées ; barre fixe en bas |

### Notes techniques et pièges déjà rencontrés

- **Ne pas utiliser `vh` directement.** La hauteur d'écran est mesurée en JavaScript et posée dans `--vh` (bornée entre 700 et 1100 px). Les petites variations de hauteur (< 130 px, barre d'adresse des téléphones qui se replie) sont ignorées, sinon la buée se redessinait pendant le défilement.
- Le canevas de buée n'est repeint que si la largeur change ou si la hauteur change de plus de 140 px.
- Le mode « figé » ne s'active que si l'écran fait moins de 1500 px de haut : au-delà, la page est considérée comme affichée en entier (vue d'ensemble du canevas) et reste à plat. Hors du canevas Design, ce garde-fou peut être simplifié.
- `prefers-reduced-motion` : pas d'animation, pas de galerie figée, la vitre est essuyée d'un coup.
- Défilement d'ancre : `scroll-margin-top: 96px` sur les sections, sauf `#prestations`.
- Le menu collant est un bloc de hauteur nulle (`position: sticky; top: 0; height: 0`) : `position: fixed` ne fonctionne pas à l'intérieur de `.rt`, parce que le conteneur crée un confinement.
- L'animation d'entrée du menu utilise `animation-fill-mode: backwards` (classe `.fb`) pour ne pas bloquer la transition de masquage.
- L'or en texte : `#F0C24F` sur fond sombre, `#96690B` ou `#B07D12` sur fond clair.
- La ville est générée par `skyline2.py` (graine 7) ; les calques descendent sous le cadre pour que le décalage de profondeur ne laisse pas de vide.
- Le contour du grand « FIMAT » du pied de page est un simple remplissage très transparent : un contour (`text-stroke`) faisait apparaître des tracés superposés avec la police variable.

## Sources et scripts (`design-source/site-web/`)

| Fichier | Rôle |
|---|---|
| `build/C2.template.html` | gabarit de la page (jetons `@@SKYLINE@@`, `@@MARQUEE@@`, `@@CARDS@@`…) : c'est ici qu'on modifie la page |
| `build/build_c.py` | données des cinq prestations (`STAGES`), bandeau défilant ; construit aussi l'ancienne version C |
| `build/build_c2.py` | assemble les deux fichiers du canevas (`project/AccueilC2.dc.html`, `project/AccueilC2Mobile.dc.html`) et des aperçus locaux |
| `build/make_site.py` | écrit le prototype autonome `site/index.html` |
| `build/skyline2.py` | dessine la ville |
| `build/shot_*.py` | captures de contrôle avec Playwright (ordinateur, téléphone, interactions) ; sortie dans `build/captures/` |
| `project/` | fichiers du canevas Design tels que publiés : propositions A (`Main`), B (`AccueilB`), C (`AccueilC`), C version 2 (`AccueilC2`), cadre téléphone (`AccueilC2Mobile`), `canvas.json` |

Les captures utilisent Chrome installé (`/usr/bin/google-chrome`) via `pip install playwright` ; adapter le chemin au besoin.
