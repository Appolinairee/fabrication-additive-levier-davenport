# Levier de verrouillage Davenport Model B — Projet Fabrication Additive

Électif « Fabrication additive » (École Centrale Casablanca) avec Howmet Aerospace Maroc : évaluer la pertinence technique et économique de la fabrication additive pour une pièce de rechange du tour automatique Davenport Model B.

## Structure

| Chemin | Contenu |
|---|---|
| `PLAN.md` | Plan du projet en 5 étapes + avancement |
| `FUNCTIONAL-ANALYSIS.md` | Analyse fonctionnelle technique (besoin, interacteurs, fonctions) |
| `analysis/` | Livrables par bloc : `system-and-environment.md` (M1), `functions.md` (M2), `constraints-and-risks.md` (M3), `releve-checklist.md` (M4/M5), `photo-observations.md`, `load-estimate.md`, `dfam-guidelines.md`, `traceability.md` (M6) |
| `course-materials/` | Supports de cours (syllabus, process & org, DfX/coût) |
| `cad-model/` | Reconstruction CAO paramétrique CadQuery : `build.py`, `parameters.json`, `output/` (STEP/STL), `preview/` (aperçu), `archives/` |
| `part-1/photos/` | Photos de la pièce réelle + archive zip |
| `howmet/` | Slides de présentation Howmet + photos terrain |
| `research/` | `part1-locking-lever.md` + `sources/` (docs OEM, catalogues, méthodes) |

## Pièces du projet

- **Pièce 1** : cam lever ≈ 15 cm → **5080-35-1 « CAM LEVER - LOCATING »** (probable — slide Howmet « Cam Lever – Locating » + topologie identique aux photos OEM eBay ; à confirmer par le repère gravé au relevé). Ancienne hypothèse : 5080-34-1 « LOCATING LEVER » (levier principal — c'est lui qui verrouille le barillet, notre pièce serait son extension)
- **Pièce 2** : support de barillet ≈ 30 cm → Revolving Head Support Ring **MB-380-2 / 5080-380-7**

## État d'avancement

- [x] Recherche documentaire + identification de la pièce
- [x] Analyse fonctionnelle technique
- [x] Reconstruction CAO photographique V3 (estimations, **pas de cotes mesurées**)
- [ ] Relevé métrologique au fablab + identification matériau
- [ ] Modèle A0 validé
- [ ] Variantes A (réplique) / B (DfAM) + simulation
- [ ] Étude économique coût/délai + conclusion
- [ ] Rapport final (`report/` à créer)

## Régénérer le modèle 3D

Depuis la racine du workspace (là où se trouve `.cad-venv`) :

```bash
.cad-venv/bin/python levier-verrouillage/cad-model/build.py
.cad-venv/bin/python levier-verrouillage/cad-model/prepare-preview.py
```
