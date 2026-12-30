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

`FUNCTIONAL-ANALYSIS.md` est une première passe à corriger et compléter. Brouillons produits dans `analysis/` (à confronter avec les membres) :

**Bloc 1 — Besoin & système** → `analysis/system-and-environment.md`
- Bête à cornes ; phases de vie ; système + environnement ; interfaces par interacteur

**Bloc 2 — Fonctions** → `analysis/functions.md`
- FAST ; fonctions de transfert ; pieuvre (mermaid) ; plan de vérification

**Bloc 3 — Contraintes & risques** → `analysis/constraints-and-risks.md` + `analysis/photo-observations.md`
- 18 contraintes tracées ; 10 risques ; défauts confirmés photos

**Bloc 4 — Terrain** → `analysis/releve-checklist.md`
- Fiche de relevé ; relevé cotes/masse/matière/usure ; validation FS/FT ; esquisse variantes

**Bloc transverse** → `analysis/traceability.md` : matrice FS ↔ FT ↔ K ↔ risque ↔ vérification ↔ mesure.

Blocs 1–3 parallélisables. Bloc 4 = goulot.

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
