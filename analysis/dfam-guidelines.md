# Guidelines DfAM — variantes du cam lever « Locating » (5080-35-1 probable)

> **⚠ Identification révisée** : pièce probablement = 5080-35-1 (extension). Les règles d'interfaces restent valides quelle que soit la pièce ; les références K# seront remappées après le relevé.

Contraintes de conception pour les variantes A (réplique) et B (DfAM), calées sur LPBF métal (316L ou 17-4PH) + reprise d'usinage. Complète `analysis/constraints-and-risks.md` §4.

## 1. Règles dures (non négociables)

- **Interfaces intouchables** : positions des alésages, trous taraudés, faces de contact, pivot — cotes d'interface identiques à l'original (K4–K12, K17)
- **Précision** : les zones de contact doivent pouvoir être **usinées après impression** → prévoir surépaisseur d'usinage (0,5–1 mm sur alésages/filets/faces portantes)
- **Détail minimal** : ≥ 1–2 mm (LPBF) ; traits/filets usinés, pas imprimés
- **Auto-support** : angles de surplomb ≥ 45° ou prévoir supports ; pas de cavité fermée piégeant la poudre
- **Matière** : 316L (corrosion, atelier) ou 17-4PH (résistance) — la fonte d'origine n'est pas imprimable telle quelle

## 2. Variante A — réplique

- Reprendre la géométrie A0 à l'identique, en ajoutant **uniquement** les surépaisseurs d'usinage sur : alésage pivot, trous taraudés, faces de contact blocs, portée d'appui
- Objectif : prouver la chaîne FA (impression → usinage → montage) sans changer la forme
- Gain attendu : délai, pas de performance — c'est la baseline

## 3. Variante B — DfAM

Libertés autorisées (chaque modif justifiée par un gain chiffré) :

- **Transitions** : rayons de raccordement optimisés sur le chemin de charge (pivot → contact bloc) — corrige le risque fatigue/concentration
- **Allègement** : évidement contrôlé du bras si la raideur le permet — gain masse sans perdre FS4
- **Faces de contact** : géométrie optimisée (surface de portée maximisée, pas de zone de rétention huile/copeaux)
- **Lumière** : forme ogive/évidée si l'espace le permet — gain matière, accès
- **Œillet** : reconstruire la zone matée en géométrie saine (le défaut d'origine n'est pas à reproduire)
- **Interdits** : changer la position des interfaces, supprimer le réglage excentrique, modifier le chemin came/galet

## 4. Critères de comparaison A vs B (étape 4)

| Critère | A | B |
|---|---|---|
| Volume / masse | baseline | à réduire |
| Supports nécessaires | — | à minimiser |
| Reprise d'usinage | identique | identique (interfaces) |
| σ_VM,max / déplacement | référence | ≤ référence |
| Complexité impression | faible | à justifier |

## 5. Vérifications avant impression plastique (validation forme)

- Le STL doit être **imprimable FDM/SLA** : pas de paroi < 1 mm, pas de trou < 2 mm non supporté
- La maquette plastique sert à valider la **forme et l'encombrement**, pas la fonction — le dire dans le rapport
