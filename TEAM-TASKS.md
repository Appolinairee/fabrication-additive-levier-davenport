# Répartition — Analyse fonctionnelle technique

## M1 — Wilfried : Besoin & système

- [ ] Finaliser la bête à cornes (à qui / sur quoi / but)
- [ ] Lister les phases de vie de la pièce (fabrication → montage → service → maintenance → remplacement)
- [ ] Documenter le système : cycle d'indexation, rôle du levier, pièces voisines (came 5080-75-1, galet/axe 5080-36/37, excentrique 5080-196, goupille 624-1, blocs 724-1…5, **levier principal 5080-34-1** si notre pièce = extension 5080-35-1)
- [ ] **Confirmer le repère gravé** : 5080-35-1 ou 5080-34-1 ? — conditionne toute l'analyse
- [ ] Décrire l'environnement machine (vibrations, huile de coupe, copeaux, température, cadence : index 0,4 s / débit ex. 75 pièces/min — source World-of-Attachments.pdf)
- [ ] Interfaces : entrée/sortie (matière, effort, information) par interacteur

**Base existante** : `analysis/system-and-environment.md` (brouillon à relire/corriger).
**Retour réunion** : le contenu présenté recoupait `constraints-and-risks.md` → harmoniser les deux.
**Livrable** : section « système & environnement » de l'analyse fonctionnelle.

## M2 — Mohamed : Fonctions

- [ ] Hiérarchiser les fonctions de service (FAST / arbre)
- [ ] Identifier les fonctions de transfert (énergie, effort, information échangés avec les interacteurs)
- [ ] Schéma pieuvre (mermaid déjà proposé dans `analysis/functions.md`)
- [ ] Établir le plan de vérification : pour chaque fonction, comment elle sera prouvée (mesure, inspection, test)
- [ ] Corriger `FUNCTIONAL-ANALYSIS.md` §3–4 en conséquence

**Base existante** : `analysis/functions.md` — mettre au propre et pousser.
**Livrable** : fonctions hiérarchisées + pieuvre + plan de vérification.

## M3 — Marie-Reine : Contraintes & risques

- [ ] Inventorier les contraintes : filets 1/4-24 / 7/16-14 / 3/8-16 (**taraudés dans le levier principal, traversants côté extension**), goupille Ø .248/.250", portée 90 %, rappel 0,012", ±0,001" entre blocs, réglage broche 3 < +0,002" — en vérifiant pour chacune si elle s'applique à NOTRE pièce ou au 5080-34-1
- [ ] Compléter avec ce qui est observable sur les photos (zones critiques, géométrie)
- [ ] Identifier les risques de défaillance : usure, fatigue, desserrage, ovalisation — et la fonction qu'ils menacent
- [ ] Lister les défauts à corriger par la reproduction (à confirmer au relevé)

**Base existante** : `analysis/constraints-and-risks.md` — continuer dessus.
**Livrable** : liste des contraintes + liste des risques/défauts.

## M4+M5 — Appolinaire + binôme : Terrain (fablab)

Un mesure, l'autre observe/documente. Fiche : `analysis/releve-checklist.md`.

- [ ] Relever la pièce au fablab (31/12)
- [ ] Rapport des mesures + photos + test matière dans `part-1/releve/`
- [ ] Validation des FS/FT sur la pièce réelle ; écarts notés
- [ ] Finalisation des points le 31/12 soir

**Livrable** : données de relevé + fonctions validées/corrigées.

## M6 — À attribuer : Coordination & synthèse

- [ ] Centraliser les livrables dans `FUNCTIONAL-ANALYSIS.md` (via `analysis/traceability.md`)
- [ ] Vérifier la cohérence entre blocs (fonctions ↔ contraintes ↔ relevé)
- [ ] Maintenir `PLAN.md` et `README.md` à jour
- [ ] Préparer la synthèse de l'analyse pour le rapport

**Livrable** : analyse fonctionnelle consolidée et validée.

## Planning validé

- **31/12** : relevé fablab (Appolinaire) + finalisation des points le soir
- **01–02/01** : chacun modélise ses variantes en parallèle
- **Suite** : impression plastique des variantes
