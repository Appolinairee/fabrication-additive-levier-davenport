# PLAN — Fabrication additive : levier de verrouillage Davenport Model B

**Objectif** : évaluer la pertinence technique et économique de la fabrication additive pour la pièce de rechange n°1 (locating lever ~5080-34-1, ≈15 cm) du Davenport Model B de Howmet Aerospace Casablanca.

**Contrainte** : la pièce physique est au fablab ; pas de machine ni de dossiers Howmet. Sources locales : `research/part1-locking-lever.md`, `part-1/photos/`, `research/sources/`.

## Avancement

- [x] Recherche documentaire + identification de la pièce
- [x] Reconstruction CAO photographique V3 (`cad-model/`, estimations visuelles — pas de cotes mesurées)
- [ ] Analyse fonctionnelle complète et validée
- [ ] Rétro-conception (relevé + A0)
- [ ] Variantes A/B + simulation
- [ ] Étude éco + rapport final

## Étape 1 — Analyse fonctionnelle du système

`FUNCTIONAL-ANALYSIS.md` est une **première passe** à corriger et compléter. Travail à faire :

- **Contraintes de la pièce** : inventorier et inférer toutes les contraintes (ajustements, filets, portée d'appui, rappel, jeux, tenue mécanique) à partir des docs OEM + observation de la pièce
- **Environnement** : caractériser ce qui agit sur la pièce (vibrations, huile de coupe, copeaux, température, cadence ~8 600 cycles/h) et ses conséquences sur les fonctions
- **Système dans son ensemble** : comprendre le cycle d'indexation et la place du levier dans la machine (came 5080-75-1, galet/axe 5080-36/37, excentrique 5080-196, goupille 624-1, blocs 724-1…5, extension 5080-35-1) — chaque pièce voisine est un interacteur à documenter
- **Défauts et usure** : relever sur la pièce réelle les points d'usure et dégradations (bord de l'œillet, jeux, ovalisation des alésages, état des faces de contact) → liste des points à corriger par la reproduction
- **Validation des fonctions** : vérifier chaque FS/FT du fichier sur la pièce physique ; corriger, compléter ou supprimer ce qui ne correspond pas
- **Variantes** : esquisser les variantes qui respecteraient les contraintes identifiées (A réplique / B DfAM) — le détail est en étape 3

**Livrable** : analyse fonctionnelle validée + liste des contraintes + liste des défauts à corriger.

## Étape 2 — Rétro-conception

- **Relevé au fablab** : cotes au pied à coulisse, masse, matière (aimant/étincelle/dureté), photos cotées, usure
- **Modèle A0** : reconstruire depuis les mesures ; cotes paramétrables via `cad-model/parameters.json`
- Validation : masse CAO vs réelle (< 5 %)

**Livrable** : A0 figé (STEP/STL) = référence.

## Étape 3 — Conception des variantes

- **A (réplique)** : A0 + surépaisseurs d'usinage sur les zones fonctionnelles
- **B (DfAM)** : mêmes interfaces, formes libérées (ogive lumière, transitions, évidement)
- Chaque modification justifiée par un gain chiffré ; les contraintes de l'étape 1 sont les critères de comparaison

**Livrable** : A et B (STEP/STL) + source paramétrique.

## Étape 4 — Vérification

- Simulation A0/A/B sous le même cas de charge (effort de verrouillage à estimer)
- Comparer déplacement/contrainte ; vérifier le débattement dans la lumière

**Livrable** : tableau comparatif (volume, masse, supports, temps, simulation).

## Étape 5 — Étude économique + conclusion

- Devis : OEM (ISMS/Hye-Tech), AM local (DPSD, 3dware, DSSF)
- Coût/délai A vs B vs achat OEM ; matrice de décision
- Conclusion : la FA est-elle pertinente pour ce volume de rechange ?

**Livrable** : section éco + conclusion + rapport final.

## Hypothèses de travail (à corriger au relevé)

1. Repère : 5080-34-1 (levier principal), pas l'extension 5080-35-1
2. Matière : fonte ou acier — test au fablab
3. Lumière carrée : espace d'accès/galet — à confirmer sur la pièce
4. Effort de verrouillage : à estimer (index 0,4 s → ~8 600 cycles/h)
