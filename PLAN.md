# PLAN — Projet Fabrication Additive : levier de verrouillage Davenport Model B

**Objectif** : démontrer (ou infirmer) la pertinence technique et économique de la fabrication additive pour la pièce de rechange n°1 (locating lever ~5080-34-1, ≈15 cm) du Davenport Model B de Howmet Aerospace Casablanca.


## État actuel

- [x] Recherche documentaire (pièce identifiée, specs fonctionnelles, sources OEM)
- [x] Modèle CAO V3 photographique (estimations, **pas de cotes mesurées**)
- [ ] Relevé physique + A0 + variantes + simulation + étude éco

## Phase 0 — Cadrage ✅ FINALISÉE

Réalisée à partir des ressources locales : recherche documentaire, photos de la pièce, documentation OEM.

- [x] Section 1 du rapport : fonctions FP/FC, critères (base : docx + recherche)
- [x] Repère présumé : 5080-34-1 (locating lever) — hypothèse de travail documentée
- [x] Fonction : verrouillage/localisation du barillet après index (documenté OEM)
- [x] Specs fonctionnelles collectées : ±0,001", +0,002", rappel 0,012", filets, Ø goupille, 90 % bearing
- [x] Sources OEM téléchargées dans `research/sources/`

**Hypothèses de travail reportées** : matière (à confirmer), effort de verrouillage (à estimer), composant dans la lumière (à confirmer sur photos/machine), repère exact 5080-34-1 vs -35-1.

**Gate** : ✅ passé — on travaille sur la base des hypothèses documentées ; tout écart sera corrigé au relevé.

## Phase 1 — Données (répartition)

| Qui | Tâche | Livrable |
|---|---|---|
| 2 pers. | Relevé sur site : C1–C15, masse, matière (aimant/étincelle/dureté), usure, photos cotees | Tableau de relevé rempli + jeu de photos |
| 1 pers. | Finaliser analyse fonctionnelle : pieuvre, critères quantifiés, QFD | Section 1 + diagramme interacteurs |
| 1 pers. | Recenser les devis : OEM (ISMS/Hye-Tech/Davenport), AM local (DPSD/3dware/DSSF) | Devis collectés |
| 1 pers. | Préparer le modèle : sortir les cotes dures de `build.py` vers `parameters.json` | `build.py` paramétrique prêt |

**Gate** : cotes C1–C15 + matière connus ; paramètres CAO alignés.

## Phase 2 — Conception (répartition)

| Qui | Tâche | Livrable |
|---|---|---|
| 1 pers. | Construire A0 depuis les mesures ; valider masse CAO vs réelle (<5 %) | A0 (STEP/STL) = référence figée |
| 1 pers. | Variante A : A0 + surépaisseurs d'usinage | A (STEP/STL) |
| 1 pers. | Variante B : DfAM (ogive lumière, transitions, évidement) | B (STEP/STL) |
| 1 pers. | Simulation A0/A/B sous même cas de charge ; vérifier débattement | Tableau comparatif simulation |
| 1 pers. | Étude éco : coûts/délais A vs B vs OEM ; matrice de décision | Section éco + conclusion |

**Gate** : B validée en simulation + coût/délai chiffrés.

## Phase 3 — Finalisation (tous ensemble)

- Rédaction finale du rapport (sections 1→5), relecture croisée
- Impression du prototype (FDM pour maquette, ou LPBF si devis validé)
- Présentation finale

## Questions ouvertes (hypothèses de travail — phase 0)

1. Quel composant traverse la lumière carrée ? Quel débattement ? → hypothèse : espace d'accès/galet ou extension 5080-35-1
2. Repère exact : 5080-34-1 seul, ou ensemble avec 5080-35-1 ? → hypothèse : levier principal 5080-34-1
3. Matière de la pièce d'origine (fonte GS / acier moulé / autre) ? → à confirmer au relevé ou test
4. Effort de verrouillage et cadence réelle ? → à estimer (index 0,4 s documenté)
5. Budget/accès pour un essai LPBF (DPSD, 3dware, DSSF) ? → devis à collecter en phase 1
