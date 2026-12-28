# Levier de verrouillage Davenport Model B — Projet Fabrication Additive

Projet d'électif « Fabrication additive » (École Centrale Casablanca) mené avec Howmet Aerospace Maroc :
évaluer la pertinence technique et économique de la fabrication additive pour une pièce de rechange
du tour automatique multibroche Davenport Model B.

## Structure

| Dossier | Contenu |
|---|---|
| `course-materials/` | Supports de cours (syllabus, process & org, DfX/coût) |
| `report/` | Notes de travail + rapport de développement produit (docx/pdf) |
| `cad-model/` | Reconstruction CAO paramétrique CadQuery (V1→V3), STEP/STL, scripts, vérifications |
| `part-1/` | Photos de la pièce réelle + archive zip |
| `howmet/` | Slides de présentation Howmet + photos terrain |
| `research/` | Deep research : identification de la pièce (5080-34-1), docs constructeur, sources |

## Pièces du projet

- **Pièce 1** : levier/bouton de verrouillage ≈ 15 cm → Locating Lever **5080-34-1** (+ Cam Lever 5080-35-1)
- **Pièce 2** : support de barillet ≈ 30 cm → Revolving Head Support Ring **MB-380-2 / 5080-380-7**

## État d'avancement

- [x] Analyse fonctionnelle (section 1 du rapport, à quantifier)
- [x] Reconstruction CAO photographique V3 (estimations, **pas de cotes mesurées**)
- [x] Deep research documentaire (nomenclature, procédures, contexte OEM)
- [ ] Relevé métrologique C1–C15 + identification matériau
- [ ] Modèle A0 validé
- [ ] Variantes A (réplique) / B (DfAM) + simulation
- [ ] Étude économique coût/délai + conclusion

## Régénérer le modèle 3D

Depuis la racine du workspace (là où se trouve `.cad-venv`) :

```bash
.cad-venv/bin/python levier-verrouillage/cad-model/build.py
.cad-venv/bin/python levier-verrouillage/cad-model/prepare-preview.py
```
