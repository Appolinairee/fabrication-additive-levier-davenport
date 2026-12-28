# PLAN — Fabrication additive : levier de verrouillage Davenport Model B

**Objectif** : évaluer la pertinence technique et économique de la fabrication additive pour la pièce de rechange n°1 (locating lever ~5080-34-1, ≈15 cm) du Davenport Model B de Howmet Aerospace Casablanca.

**Contrainte** : la pièce physique est au fablab ; pas de machine ni de dossiers Howmet. Sources locales : `research/part1-locking-lever.md`, `part-1/photos/`, `research/sources/`.

## Avancement

- [x] Recherche documentaire + identification de la pièce
- [x] Modèle CAO V3 photographique (`cad-model/`, estimations visuelles)
- [x] Analyse fonctionnelle technique (`FUNCTIONAL-ANALYSIS.md`)
- [ ] Relevé fablab → A0 → variantes → simulation → étude éco

## Étape 1 — Analyse fonctionnelle (terminée, à valider)

`FUNCTIONAL-ANALYSIS.md` : bête à cornes, pieuvre (10 interacteurs), 9 fonctions de service, ~25 fonctions techniques. Reste à faire : validation sur la pièce réelle au relevé.

## Étape 2 — Rétro-conception

- **Relevé au fablab** : cotes au pied à coulisse, masse, matière (aimant/étincelle/dureté), photos cotées, usure
- **Modèle A0** : reconstruire depuis les mesures ; rendre les cotes paramétrables via `cad-model/parameters.json`
- Validation : masse CAO vs réelle (< 5 %)

**Livrable** : A0 figé (STEP/STL) = référence.

## Étape 3 — Conception des variantes

- **A (réplique)** : A0 + surépaisseurs d'usinage sur les zones fonctionnelles
- **B (DfAM)** : mêmes interfaces, formes libérées (ogive lumière, transitions, évidement)
- Chaque modification justifiée par un gain chiffré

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
