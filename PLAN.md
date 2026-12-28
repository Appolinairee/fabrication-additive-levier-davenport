# PLAN — Projet Fabrication Additive : levier de verrouillage Davenport Model B

**Objectif** : démontrer (ou infirmer) la pertinence technique et économique de la fabrication additive pour la pièce de rechange n°1 (locating lever ~5080-34-1, ≈15 cm) du Davenport Model B de Howmet Aerospace Casablanca. Livrable : rapport de développement produit complet.

**Équipe** : 5 personnes. **Point dur** : la pièce physique et la machine ne sont accessibles que sur site Howmet → le relevé doit être planifié tôt.

## État actuel

- [x] Recherche documentaire (pièce identifiée, specs fonctionnelles, sources OEM)
- [x] Modèle CAO V3 photographique (estimations, **pas de cotes mesurées**)
- [ ] Relevé physique + A0 + variantes + simulation + étude éco

## Phase 0 — Cadrage (tous ensemble, ~3 jours)

- Valider la section 1 du rapport (fonctions FP/FC, critères) avec Howmet
- Confirmer : repère exact de la pièce, rôle dans le cycle, composant dans la lumière, effort de verrouillage, matière
- Demander : plan 5080-34-1 / page 5 du Parts List Book, photos cotees, autorisation de relevé

**Gate** : section 1 figée + accès relevé confirmé.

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

## Questions ouvertes (à résoudre en phase 0)

1. Quel composant traverse la lumière carrée ? Quel débattement ?
2. Repère exact : 5080-34-1 seul, ou ensemble avec 5080-35-1 ?
3. Matière de la pièce d'origine (fonte GS / acier moulé / autre) ?
4. Effort de verrouillage et cadence réelle sur la machine ?
5. Budget/accès pour un essai LPBF (DPSD, 3dware, DSSF) ?
