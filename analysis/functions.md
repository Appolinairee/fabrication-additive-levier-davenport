# Fonctions — Cam Lever « Locating » (Davenport Model B)

> **⚠ Révision d'identification** : la pièce est **probablement le 5080-35-1** (extension cam lever), pas le 5080-34-1. L'arbre FAST ci-dessous (FS1–FS9) est écrit sous l'hypothèse « levier principal » — voir `FUNCTIONAL-ANALYSIS.md` §3a pour les fonctions reformulées sous l'hypothèse dominante. Les contraintes excentrique/bearing/pin (K3, K4–K9, K19–K23) appartiennent vraisemblablement au 5080-34-1.

Livrable M2 (brouillon interne pour confrontation). Suite de `FUNCTIONAL-ANALYSIS.md` et `analysis/system-and-environment.md`.

## 1. Arbre des fonctions de service (FAST)

```
FS1 Verrouiller et localiser la tête tournante après indexation        [Principale — Barillet]
├── FT1.1 Recevoir l'ordre de verrouillage de la came                  [contrainte cycle]
├── FT1.2 Engager le contact avec les blocs (côté angle d'abord)       [K2 : rappel 0,012"]
├── FT1.3 Reporter l'effort sur les 5 blocs simultanément              [K1 : ±0,001"]
├── FT1.4 Maintenir la position pendant l'usinage                      [K15 : index 0,4 s, débit ex. 75 p/min]
└── FT1.5 Libérer la tête en fin de cycle                              [K10 : dégagement complet]

FS2 Dégager les blocs pendant la rotation du barillet                  [Principale — Blocs 724]
├── FT2.1 Suivre la came sur toute la course d'index                   [FT3.1]
├── FT2.2 Occuper une position à l'écart des blocs                     [K10]
└── FT2.3 Revenir en position de verrouillage à la fin de course        [reproductibilité]

FS3 Transmettre l'effort de la came au levier                          [Contrainte — Came 5080-75-1]
├── FT3.1 Convertir rotation came → basculement levier                 [galet/axe 5080-36/37]
├── FT3.2 Absorber les à-coups d'engagement/dégagement                  [durabilité contact]
└── FT3.3 Limiter l'usure du contact came/levier                        [lubrification, matière]

FS4 Reporter l'effort de verrouillage sans se déformer                 [Contrainte — Blocs 724/729]
├── FT4.1 Diffuser l'effort dans la structure                          [K14 : effort à estimer]
├── FT4.2 Conserver la géométrie des faces de contact                   [K9 : portée 90 %]
└── FT4.3 Éviter la flexion parasite du bras                           [raideur]

FS5 Permettre le réglage de position                                   [Complémentaire — Réglage]
├── FT5.1 Autoriser un déplacement de réglage en position montée       [excentrique 5080-196, rectifié]
├── FT5.2 Verrouiller le réglage une fois obtenu                        [pas de déréglage]
├── FT5.3 Rendre le réglage mesurable                                   [K3 : broche 3 < +0,002", spindle 5 aussi]
└── FT5.4 Régler la pression du contact came/levier                     [roll pressure, TT-5080-34-1]

FS6 Résister aux vibrations sans desserrage ni jeu                     [Contrainte — Environnement]
├── FT6.1 Résister aux vibrations sans jeu au pivot                    [stud 624-1 en coussinets bronze — usure documentée OEM, kit 624-2-SA]
└── FT6.2 Éviter les résonances propres du bras                        [fréquences propres]

FS7 Résister à l'huile, aux copeaux et à la température                [Contrainte — Environnement]
├── FT7.1 Résister à l'huile de coupe et aux copeaux                   [matière, rétentions]
└── FT7.2 Tenir la température d'atelier                               [jeux, dilatation]

FS8 Rester interchangeable avec la pièce d'origine                     [Contrainte — Maintenance]
└── FT8.1 Respecter les cotes d'interface (ouverture, entraxe, blocs)  [relevé C1–C15]

FS9 Se monter/remplacer avec les outillages existants                 [Contrainte — Maintenance]
├── FT9.1 Se monter avec goupille et vis existantes                    [K4–K8 : Ø, filets]
└── FT9.2 Se régler sur la machine sans retouche                       [K9 : portée 90 %]
```

## 2. Fonctions de transfert (flux pièce ↔ interacteurs)

| Flux | De → Vers | Support physique | Fonction |
|---|---|---|---|
| Énergie (mouvement) | Came 5080-75-1 → levier | Galet 5080-36 / axe 5080-37 | FT2.1, FT3.1 |
| Énergie (effort) | Levier → blocs 724 / barillet | Faces de contact | FT1.3, FT4.x |
| Information (position) | Levier → barillet | Contact de verrouillage | FT1.3, K1 |
| Information (ordre) | Came → levier | Profil de came | FT1.1 |
| Réglage | Mainteneur/excentrique → levier | Bague 5080-196 + vis 3/8-16 | FT5.x |
| Support mécanique | Bâti → levier | Goupille 624-1 Ø .250" | FT6.1, FT9.1 |
| Lubrification | Système Bijur → galet/bagues | Canaux de graissage | FT3.3, FT7.1 |

## 3. Plan de vérification

| Fonction | Mode de vérification | Moment |
|---|---|---|
| FS1 / FT1.2–1.3 | Contrôle des 5 blocs à ±0,001" (tech tip ST-6183) ; mesure rappel 0,012" | Relevé + essai montage |
| FS2 / FT2.x | Observation du dégagement pendant l'index ; course du levier | Relevé + fonctionnement |
| FS3 / FT3.x | État du galet/axe (usure, rotation libre) ; lubrification | Relevé |
| FS4 / FT4.x | Calcul de contrainte sous effort de verrouillage ; portée au bleu 90 % | Simulation + montage |
| FS5 / FT5.x | Réglage broche 3 < +0,002" ; verrouillage du réglage | Essai montage |
| FS6 / FT6.x | Jeu au pivot ; observation vibratoire | Relevé + service |
| FS7 / FT7.x | Matière (aimant/étincelle) ; état surfaces | Relevé |
| FS8 / FT8.x | Comparaison cotes A0 vs pièce réelle | Relevé |
| FS9 / FT9.x | Montage avec goupille/vis réelles ; filets | Essai montage |

## 4. Schéma pieuvre

```mermaid
graph TD
    CAME[Came 5080-75-1<br/>mouvement] -->|énergie| LEVIER[CAM LEVER 5080-35-1 ?<br/>pièce étudiée]
    GALET[Galet/axe 5080-36/37] -->|contact roulant| CAME
    LEVIER -->|effort came→levier| LEVIER2[Levier principal 5080-34-1]
    LEVIER2 -->|effort + position ±0,001"| BLOC[Blocs 724-1…5 + 729]
    BLOC -->|verrouillage| BARILLET[Tête tournante 8-SA]
    EXC[Excentrique 5080-196] -->|réglage +0,002"| LEVIER
    GOUPILLE[Goupille 624-1] -->|pivot| LEVIER
    BATI[Bâti machine] -->|support| LEVIER
    LUB[Lubrification Bijur] -->|huile| GALET
    ENV[Environnement<br/>vibrations · huile · copeaux · T°] -.->|contraintes| LEVIER
    MAINT[Mainteneur] -->|montage / réglage / remplacement| LEVIER
```
