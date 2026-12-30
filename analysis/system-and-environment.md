# Système & environnement — Levier de verrouillage (Davenport Model B)

Livrable M1. Sources : `research/part1-locking-lever.md`, `research/sources/davenport/`, photos `part-1/photos/`, slides `howmet/`.

## 1. Bête à cornes (besoin)

- **Pourquoi** : la pièce d'origine est obtenue par moulage puis usinage ; l'approvisionnement d'une rechange immobilise la machine. La pièce n'est pas obsolète — le besoin vient du délai et du coût de l'achat OEM.
- **Quoi, étendu à** : le levier de verrouillage, en interaction avec le barillet (tête tournante 8-SA) du Davenport Model B.
- **But** : verrouiller et localiser le barillet après chaque indexation, pour que les broches soient positionnées avec précision avant l'usinage — malgré vibrations, huile et cadence.

## 2. Phases de vie

| Phase | Activité | Exigences propres à la phase |
|---|---|---|
| Fabrication | Coulée/fondue (origine) ou imprimée (variante) | Forme, matériau, propriétés du procédé |
| Montage | Fixation sur le bâti : goupille 624-1, excentrique 5080-196, réglage | Perçages .248/.250", filets 1/4-20 / 7/16-14 / 3/8-16, portée 90 %, réglage sans retouche |
| Service | ~8 600 index/h : verrouillage/déverrouillage en continu | Fonctions principales FS1–FS4, tenue vibratoire et chimique |
| Maintenance | Graissage, contrôle d'usure, remplacement | Accessibilité, interchangeabilité, démontabilité |
| Fin de vie | Casse, rebut | Hors périmètre |

## 3. Système

### 3.1 Machine

Tour automatique multibroche à cames (5 broches). Le barillet central porte les 5 broches et tourne d'un cran (72°) à chaque indexation (~0,4 s). Pendant qu'une broche est usinée, les autres sont indexées, alimentées ou éjectées. Le train de cames pilote l'ensemble.

### 3.2 Cycle du levier

1. Fin d'usinage de la broche en position → la came de localisation et serrage (5080-75-1) agit sur le levier via le galet (5080-36/axe 5080-37)
2. Le levier se déverrouille et dégage les blocs de localisation (724-1…5) + bloc de levier (729)
3. Le barillet indexe (rotation 72°)
4. Le levier revient en position et verrouille le barillet : les 5 blocs de localisation doivent tomber à ±0,001", avec rappel de 0,012" à la fermeture (contact côté angle d'abord)
5. Réglage de la position par bague excentrique (5080-196), broche 3 < +0,002"

### 3.3 Pièces voisines (interacteurs directs)

| Pièce | Repère | Relation avec le levier |
|---|---|---|
| Came de localisation et serrage | 5080-75-1 | Actionne le levier à chaque cycle |
| Galet + axe | 5080-36 / 5080-37 | Roulement du contact came → levier |
| Bague excentrique | 5080-196 | Réglage de position du levier |
| Goupille d'axe (soft pin) | 624-1, Ø .250" | Pivot du levier dans le bâti |
| Blocs de localisation | 724-1…5 + 729 | Surfaces de contact en fermeture |
| Extension du levier | 5080-35-1 | Prolonge le bras (rôle à confirmer au relevé) |
| Arbre de came | 5080-69/75-1 | Porte la came, entraîné par la distribution |

## 4. Environnement

| Agent | Contrainte sur la pièce |
|---|---|
| Vibrations machine | Jeu au pivot, tenue du verrouillage, résonances du bras |
| Huile de coupe | Corrosion, collage des surfaces de contact, lubrification du galet |
| Copeaux | Usure/accumulation sur les faces, risque de blocage |
| Température d'atelier | Dilatation, jeux fonctionnels |
| Cadence | ~8 600 cycles/h → ~24 M cycles/an en service continu : usure, fatigue |
| Mainteneur | Montage/démontage avec outillages existants, réglage au comparateur |

## 5. Interfaces (entrée/sortie par interacteur)

| Interacteur | Entrée vers la pièce | Sortie de la pièce |
|---|---|---|
| Came 5080-75-1 | Mouvement (via galet) | — |
| Blocs 724 / barillet | — | Effort de verrouillage, position |
| Bâti | Support, pivot (goupille) | Réaction d'appui |
| Excentrique 5080-196 | Réglage | Position réglée |
| Lubrification (Bijur) | Huile sous pression | — |
| Mainteneur | Main, outillage | Pièce montée, réglée |

## 6. Points ouverts (à lever au relevé fablab)

- Composant traversant la lumière carrée (accès galet ? extension 5080-35-1 ?)
- Repère exact : 5080-34-1 seul ou ensemble -SA
- Effort de verrouillage réel
- État d'usure constaté (bord de l'œillet, jeux, ovalisation)
