# Système & environnement — Cam Lever « Locating » (Davenport Model B)

> **⚠ Révision d'identification** : pièce probablement = **5080-35-1** (extension cam lever). Le système décrit ci-dessous reste valide — c'est le contexte machine. La pièce étudiée est le **maillon came → levier principal**, pas le verrou du barillet.

Livrable M1. Sources : `research/part1-locking-lever.md`, `research/sources/davenport/`, photos `part-1/photos/`, slides `howmet/`.

## 1. Bête à cornes (besoin)

- **Pourquoi** : la pièce d'origine est obtenue par moulage puis usinage ; l'approvisionnement d'une rechange immobilise la machine. La pièce n'est pas obsolète — le besoin vient du délai et du coût de l'achat OEM.
- **Quoi, étendu à** : le levier de verrouillage, en interaction avec le barillet (tête tournante 8-SA) du Davenport Model B.
- **But** : verrouiller et localiser le barillet après chaque indexation, pour que les broches soient positionnées avec précision avant l'usinage — malgré vibrations, huile et cadence.

## 2. Phases de vie

| Phase | Activité | Exigences propres à la phase |
|---|---|---|
| Fabrication | Coulée/fondue (origine) ou imprimée (variante) | Forme, matériau, propriétés du procédé |
| Montage | Fixation sur le levier principal : goupille 624-1, excentrique 5080-196, réglage | Perçages .248/.250", filets 1/4-24 / 7/16-14 / 3/8-16 (traversants côté extension), portée 90 %, réglage sans retouche |
| Service | Index+avance 0,4 s ; débit documenté jusqu'à 75 pièces/min : verrouillage/déverrouillage en continu | Fonctions principales FS1–FS4, tenue vibratoire et chimique |
| Maintenance | Graissage, contrôle d'usure, remplacement | Accessibilité, interchangeabilité, démontabilité |
| Fin de vie | Casse, rebut | Hors périmètre |

## 3. Système

### 3.1 Machine

Tour automatique multibroche à cames (5 broches). Le barillet central porte les 5 broches et tourne d'un cran (72°) à chaque indexation. Pendant qu'une broche est usinée, les autres sont indexées, alimentées ou éjectées. Le train de cames pilote l'ensemble.

**Spécifications machine — valeurs sourcées** (catalogue `research/sources/davenport/World-of-Attachments.pdf`) :

| Grandeur | Valeur | Source exacte |
|---|---|---|
| Index + avance | **0,4 s constant** (« indexing head, feeding stock, etc. – 2/5 second constant ») | Specs Model B |
| Index tête (nouveau servo) | 0,3 s (« industry's fastest index time ») | Section servo Model B |
| Débit documenté | **75 pièces/min** — exemple laiton, 8 filets (capacité démontrée, pas cadence nominale) | Texte marketing catalogue |
| Vitesse broches | 500–4 500 tr/min (autre version : 50–3 850) | Specs |
| Puissance | 10 hp | Specs |
| Arbre d'entraînement / roue à main | 1 500 / 750 tr/min | Specs |

**Règle** : ne jamais déduire une cadence de l'index seul — le cycle complet = index + usinage + transferts, non documenté. Le 75 p/min est une borne haute de débit pour un job simple ; la cadence réelle de la machine Howmet dépend de ses pièces.

### 3.2 Cycle du levier

1. Fin d'usinage de la broche en position → la came de localisation et serrage (5080-75-1) agit sur le levier via le galet (5080-36/axe 5080-37)
2. Le levier se déverrouille et dégage les blocs de localisation (724-1…5) + bloc de levier (729)
3. Le barillet indexe (rotation 72°)
4. Le levier revient en position et verrouille le barillet : les 5 blocs de localisation doivent tomber à ±0,001", avec rappel de 0,012" à la fermeture (contact côté angle d'abord)
5. Réglage de la position par bague excentrique (5080-196), broche 3 < +0,002" (spindles 3 **et** 5 contrôlés au comparateur)

### 3.3 Montage réel (procédure TT-5080-34-1, transcription OCR)

- Le levier **se monte dans une ouverture du bâti** (mesurée au planer gauge) : ses faces latérales portent à ~90 % au bleu ; la goupille 624-1 le maintient en position. Attention au « pick-up » : ne pas rayer les surfaces.
- La **bague excentrique 5080-196** est insérée côté gauche et **rectifiée sur rectifieuse** (.002" au-delà de la cote) pour épouser l'ouverture de la machine — c'est un réglage par ajustement, pas seulement par rotation.
- L'**extension 5080-35-1** se fixe sur le levier et porte le **galet** contre la came ; le blocage se fait par vis 7/16-14 et 3/8-16.
- **Pression du galet réglable** (« Set roll pressure », instruction book) → l'effort de verrouillage est ajustable sur machine.
- Perçage goupille : Ø .248" sur ~**3/4"** de profondeur, soft pin Ø .250" ; filets : **1/4-24** × 1/2" (834-10-8), 7/16-14, 3/8-16 — **taraudés dans le levier principal ; la vis ne fait que traverser l'extension**.

### 3.4 Pièces voisines (interacteurs directs)

| Pièce | Repère | Relation avec le levier |
|---|---|---|
| Came de localisation et serrage | 5080-75-1 | Actionne le levier à chaque cycle |
| Galet + axe | 5080-36 / 5080-37 | Roulement du contact came → levier |
| Bague excentrique | 5080-196 | Réglage de position du levier |
| Goupille d'axe (soft pin) | 624-1, Ø .250" | Pivot du levier dans le bâti |
| Blocs de localisation | 724-1…5 + 729 | Surfaces de contact en fermeture |
| Extension du levier | 5080-35-1 | **Probablement NOTRE pièce** — prolongement portant le galet vers la came (slide Howmet « Cam Lever – Locating ») ; à confirmer par repère gravé |
| Arbre de came | 5080-69/75-1 | Porte la came, entraîné par la distribution |

## 4. Environnement

| Agent | Contrainte sur la pièce |
|---|---|
| Vibrations machine | Jeu au pivot, tenue du verrouillage, résonances du bras |
| Huile de coupe | Corrosion, collage des surfaces de contact, lubrification du galet |
| Copeaux | Usure/accumulation sur les faces, risque de blocage |
| Température d'atelier | Dilatation, jeux fonctionnels |
| Cadence | Index 0,4 s (catalogue) ; débit max documenté 75 pièces/min → borne haute ~39 M cycles/an en continu | World-of-Attachments.pdf |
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

- **Repère exact : 5080-35-1 (probable) ou 5080-34-1 ?** — lecture du repère gravé en priorité absolue ; si 5080-34-1, toute l'analyse fonctionnelle est à reprendre
- Composant traversant la lumière carrée (accès galet ? organe mobile ?)
- Effort transmis came → levier (si extension) ou effort de verrouillage (si levier principal)
- État d'usure constaté (bord de l'œillet, jeux, ovalisation)
