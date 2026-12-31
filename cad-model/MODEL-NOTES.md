# Levier Davenport — prototype photographique V3

> **⚠ Identification révisée** : la pièce est **probablement le cam lever 5080-35-1 « CAM LEVER - LOCATING »** (extension du levier principal 5080-34-1), pas le levier principal — à confirmer par le repère gravé. Le modèle reste une maquette de la **forme photographiée**, quel que soit le repère : ses cotes sont des estimations, pas des mesures.

Cette reconstruction permet de comparer la forme et de réaliser une maquette plastique. Elle repose sur les photos de `../part-1/photos/`, notamment les vues de 11.51.07, 12.51.10 (1), 12.51.13 (1), 12.51.20 (2), 12.51.25 et 12.51.31 (1). Les copies de certaines photos ne sont pas des prises de vue supplémentaires.

## Fichiers utiles

- `output/levier-prototype.stl` : maillage imprimable, coordonnées en millimètres.
- `output/levier-prototype.step` : solide CAO pour FreeCAD, Fusion, SolidWorks, etc.
- `output/levier-v2.*`, `output/levier-v3.*` : exports figés des versions précédentes.
- `output/mesh.json`, `output/verification.json` : maillage et rapport de contrôles.
- `build.py`, `parameters.json` : source paramétrique et paramètres modifiables.
- `preview/preview-local.html` : aperçu tournant autonome, ouvrable dans un navigateur, sans connexion ni serveur.
- `preview/check-*.png` : captures de vérification de l'aperçu.
- `archives/v1/`, `archives/v2/` : sources et exports des versions initiales.

Le modèle a une face plane à Z=0. Les reliefs et rampes sont sur l'autre face. La lumière centrale traverse la pièce. Les deux alésages principaux, le gros trou latéral du cadre et le trou radial de l'œillet sont modélisés. Dans la paroi opposée au gros taraudage, un petit relief bombé figure l’élément métallique visible sur les photos. Sa nature n’est pas identifiée : ce relief solidaire n’est pas une reproduction de mécanisme.

## Ce qui reste estimé

**Aucune cote réelle n'a été fournie.** L'encombrement de 120,00 × 50,00 × 24 mm est une convention de reconstruction, pas une mesure de l'original. Les positions, rayons, épaisseurs et diamètres sont estimés. Les reliefs de fonderie sont simplifiés par des rampes arrondies. Deux taraudages sont creusés dans la géométrie : trou latéral du cadre et trou radial de l’œillet. Leur profil triangulaire est illustratif, non normalisé ; les pas de 1,4 mm et 0,8 mm et les profondeurs sont des hypothèses. Ils ne garantissent pas la compatibilité avec un boulon réel. Les deux alésages principaux restent lisses, conformément à ce qui peut être établi sur les photos. L'usure et les dégâts de l'œillet ne sont pas reproduits.

Cette V3 ne constitue pas le modèle A0 validé du rapport. Un maillage fermé confirme la cohérence du fichier, pas la conformité de la pièce ni son interchangeabilité.

## Impression de la maquette

Ouvrir le STL dans le slicer, vérifier les unités en millimètres et poser la grande face plane sur le plateau. Examiner l'aperçu des couches et les éventuels supports des trous horizontaux. Les réglages de matière, remplissage et supports dépendent de l'imprimante. Le prototype sert à examiner la forme ; aucune résistance ou fonction sur la machine n'est validée.

Pour fixer une première échelle, mesurer la longueur hors tout et renseigner `echelle = longueur_mesuree / 119.99565`. Cela ne corrige pas les erreurs de proportions : relever ensuite les diamètres, entraxes, dimensions de fenêtre et épaisseurs séparément. Modifier les paramètres puis régénérer, plutôt que déformer le STL.

## Régénération

Environnement local installé dans `.cad-venv` dans le dossier parent, avec CadQuery 2.8.0 et trimesh. Depuis le dossier `fabrication additive` :

```bash
.cad-venv/bin/python levier-verrouillage/cad-model/build.py
```

Le script produit STEP, STL, maillage JSON et rapport de vérification. `parameters.json` pilote tout le modèle mesurable : échelle, épaisseurs, diamètres, fenêtre, pas de filets **et positions des features** (`pt_alesage_grand`, `pt_oeillet`, `pt_fenetre`, `pt_trou_lateral_*`, `z_trou_lateral_*`, `relief_bombe_*`). Restent codés en dur dans `build.py` : le contour 2D (`contour()`), l'enveloppe de hauteur et l'arrondi de bord (`cap_profile`) — à adapter manuellement si les proportions réelles diffèrent. Après une modification de géométrie, régénérer aussi l’aperçu depuis le STL :

```bash
.cad-venv/bin/python levier-verrouillage/cad-model/prepare-preview.py
```

Ce script utilise le STL livré, sans géométrie illustrative différente. Pour actualiser le fichier autonome, utiliser le script `render.py` du skill visualize sur le fragment généré, avec `--force`.

Les exports utilisent l'API officielle CadQuery : https://cadquery.readthedocs.io/en/latest/importexport.html

## Corrections de la V2

Deux rainures hélicoïdales réelles ont été ajoutées aux passages latéraux. Le grand talon a maintenant une épaisseur continue jusqu’à son bord arrondi ; le disque n’est plus posé sur un socle plus large. L’absence du rebord est vérifiée par un point de contrôle dans le solide, les rainures par leur enlèvement de matière. Les fichiers V1 sont conservés dans `archives/v1/`.

## Variantes A et B

`variants/build-variants.py` génère deux variantes depuis `parameters.json` (mêmes estimations, aucune cote mesurée) :

- **`output/levier-A.*`** — réplique avec surépaisseurs d'usinage : alésages et trous latéraux réduits (0,5 mm/face sur le grand alésage, moins sur les autres) pour re-perçage/alésage après impression. Filets non modélisés (usinés après coup).
- **`output/levier-B.*`** — DfAM : interfaces identiques à A, formes libérées — coins de fenêtre rayonnés 6 mm, rayons de bord 3,5 mm, base allégée à 6,5 mm, poche de décharge ellipsoïdale dans la zone pleine à droite de la fenêtre. Hypothèses à recaler sur le relevé.

Régénération :

```bash
.cad-venv/bin/python levier-verrouillage/cad-model/variants/build-variants.py
```

Le prototype V3 garde ses rainures hélicoïdales illustratives (`taraudages_visuels`, actif par défaut) ; les variantes les désactivent car leurs filets seront usinés. `rayon_bords` est un paramètre de `parameters.json` (défaut 2,0 mm).

## Corrections de la V3

- Transitions longitudinales en courbes tangentes, à la place des rampes planes de la V2.
- Talon sous le disque relevé à 13,2 mm pour un bossage de 14 mm : épaulement réduit à 0,8 mm.
- Œillet raccordé à une partie pleine de 20 mm, pour une face circulaire à 21 mm : collerette réduite à 1 mm. Contour extérieur de l’œillet circulaire, raccord vers le cadre courbe.
- Arrondis de 2 mm aux bords extérieurs supérieurs du cadre. Les raccords de coin restent simplifiés : aucun relevé métrologique des courbures n’est disponible.
- Trois entrées évasées à profil circulaire : gros trou latéral, petit trou latéral et entrée supérieure du petit alésage.
- Filets hélicoïdaux droits de pas constant, plus serrés et moins profonds (1,4/0,42 mm et 0,8/0,25 mm). Profil triangulaire illustratif, non normalisé. Chaque tour est soustrait séparément pour stabiliser le calcul CAO.
- Petit trou traversant supposé remplacé par un relief bombé illustratif dans la paroi de la lumière.

Les photos ne permettent pas de garantir les rayons exacts, une conicité éventuelle, le standard de visserie, le jeu d’impression ou l’interchangeabilité. L’ouverture reste traversante, de section arrondie constante : sa variation en profondeur n’a pas été inventée faute d’information suffisante.

Les contrôles vérifient un solide CAO unique valide, un STEP réimportable et un STL fermé. Une soudure des sommets du maillage à 0,0001 mm supprime les coutures numériques des outils hélicoïdaux ; aucun lissage du volume n’est appliqué. Le volume du STEP réimporté est comparé à la source avec un seuil relatif de 0,1 % et le STL avec 0,5 %. Les anciens fichiers sont conservés dans `archives/v1/` et `archives/v2/`.
