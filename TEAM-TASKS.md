# Répartition — Analyse fonctionnelle technique

Six membres. Blocs 1–3 parallélisables (docs + photos). Bloc 4 = goulot (pièce physique au fablab).

## Membre 1 — Besoin & système

- [ ] Finaliser la bête à cornes (à qui / sur quoi / but)
- [ ] Lister les phases de vie de la pièce (fabrication → montage → service → maintenance → remplacement)
- [ ] Documenter le système : cycle d'indexation, rôle du levier, pièces voisines (came 5080-75-1, galet/axe 5080-36/37, excentrique 5080-196, goupille 624-1, blocs 724-1…5, extension 5080-35-1)
- [ ] Décrire l'environnement machine (vibrations, huile de coupe, copeaux, température, cadence ~8 600 cycles/h)
- [ ] Interfaces : entrée/sortie (matière, effort, information) par interacteur

**Livrable** : section « système & environnement » de l'analyse fonctionnelle.

## Membre 2 — Fonctions

- [ ] Hiérarchiser les fonctions de service (FAST / arbre)
- [ ] Identifier les fonctions de transfert (énergie, effort, information échangés avec les interacteurs)
- [ ] Dessiner le schéma pieuvre (interacteurs ↔ fonctions)
- [ ] Établir le plan de vérification : pour chaque fonction, comment elle sera prouvée (mesure, inspection, test)
- [ ] Corriger `FUNCTIONAL-ANALYSIS.md` §3–4 en conséquence

**Livrable** : fonctions hiérarchisées + pieuvre + plan de vérification.

## Membre 3 — Contraintes & risques

- [ ] Inventorier les contraintes : filets (1/4-20, 7/16-14, 3/8-16), goupille Ø .248/.250", portée 90 %, rappel 0,012", ±0,001" entre blocs, réglage broche 3 < +0,002"
- [ ] Compléter avec ce qui est observable sur les photos (zones critiques, géométrie)
- [ ] Identifier les risques de défaillance : usure, fatigue, desserrage, ovalisation — et la fonction qu'ils menacent
- [ ] Lister les défauts à corriger par la reproduction (à confirmer au relevé)

**Livrable** : liste des contraintes + liste des risques/défauts.

## Membres 4 & 5 — Terrain (fablab)

- [ ] Préparer la fiche de relevé (cotes, photos cotées, masse, matière, usure) — à partir des livrables des membres 1–3
- [ ] Relevé sur la pièce : mesures au pied à coulisse, test matière (aimant/étincelle/dureté), état d'usure, photos
- [ ] Observer et documenter : composant dans la lumière carrée, rôle de l'œillet, faces de contact
- [ ] Valider chaque FS/FT du fichier sur la pièce réelle ; noter écarts et fonctions manquantes

**Livrable** : données de relevé + fonctions validées/corrigées.

## Membre 6 — Coordination & synthèse

- [ ] Centraliser les livrables des membres 1–5 dans `FUNCTIONAL-ANALYSIS.md`
- [ ] Vérifier la cohérence entre blocs (fonctions ↔ contraintes ↔ relevé)
- [ ] Maintenir `PLAN.md` et `README.md` à jour
- [ ] Préparer la synthèse de l'analyse pour le rapport

**Livrable** : analyse fonctionnelle consolidée et validée.
