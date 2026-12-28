# Analyse fonctionnelle — Levier de verrouillage (locating lever, Davenport Model B)

Méthode : bête à cornes → pieuvre (interacteurs) → fonctions de service → fonctions techniques → critères. Sources : `research/RESEARCH-part1-locking-lever.md`, nomenclature OEM, tech tips Davenport, docx du rapport.

## 1. Bête à cornes (besoin)

- **À qui** : la machine Davenport Model B (et indirectement l'opérateur/maintenance)
- **Sur quoi** : le barillet (tête tournante 8-SA) et son système d'indexation
- **Dans quel but** : verrouiller et localiser le barillet après chaque indexation, pour que les broches soient positionnées avec précision avant usinage — malgré vibrations, huile et cadence (~8 600 index/h)
- **Validation du besoin** : la pièce est au catalogue OEM (non obsolète) → le besoin de rechange vient du **coût et du délai d'approvisionnement**, pas de la disparition. À confirmer avec Howmet (volume annuel de casse).

## 2. Pieuvre — interacteurs

| Interacteur | Relation avec la pièce |
|---|---|
| Tête tournante (barillet 8-SA) | Reçoit le verrouillage ; porte les 5 blocs de localisation 724-1…5 |
| Came de localisation et serrage (5080-75-1, sur arbre 5080-69/75-1) | Actionne le levier à chaque cycle |
| Blocs de localisation (724-1…5) + bloc de levier (729) | Surfaces de contact en fermeture |
| Galet (5080-36) + axe (5080-37) | Roulement du contact came→levier |
| Bague excentrique (5080-196) | Réglage de position du levier |
| Goupille d'axe (624-1, soft pin Ø .250") | Pivot du levier dans le bâti |
| Bâti / lit machine | Support, ouverture de montage (cote au planer gauge) |
| Lubrification (système Bijur) | Huile sous pression vers galet/bagues |
| Environnement | Vibrations, huile de coupe, copeaux, température d'atelier |
| Mainteneur | Montage, réglage, remplacement |

## 3. Fonctions de service (verbe + complément)

| Repère | Fonction de service | Type | Interacteur visé |
|---|---|---|---|
| FS1 | Verrouiller et localiser la tête tournante après chaque indexation | Principale | Barillet |
| FS2 | Dégager les blocs de localisation pendant la rotation du barillet | Principale | Blocs 724 / barillet |
| FS3 | Transmettre l'effort de la came au levier (via galet) | Contrainte | Came 5080-75-1 |
| FS4 | Reporter l'effort de verrouillage sur les blocs sans se déformer | Contrainte | Blocs 724 / bloc 729 |
| FS5 | Permettre le réglage de position (bague excentrique) | Complémentaire | Réglage |
| FS6 | Résister aux vibrations sans desserrage ni jeu | Contrainte | Environnement |
| FS7 | Résister à l'huile, aux copeaux et à la température | Contrainte | Environnement |
| FS8 | Rester interchangeable avec la pièce d'origine | Contrainte | Maintenance |
| FS9 | Se monter/remplacer avec les outillages existants (goupille, perçages) | Contrainte | Maintenance |

## 4. Fonctions techniques (issues des solutions actuelles)

| FS | Solution technique actuelle (d'après nomenclature/procédures) |
|---|---|
| FS1/FS2 | Bras de levier + galet roulant sur la came 5080-75-1 ; course calculée pour dégager puis venir en contact |
| FS3 | Galet 5080-36 sur axe 5080-37, came solidaire de l'arbre 5080-69/75-1 |
| FS4 | Faces de contact levier/blocs ; portée au bleu 90 % ; rappel 0,012" |
| FS5 | Bague excentrique 5080-196 + vis de blocage ; réglage broche 3 < +0,002" |
| FS6 | Masse du bras, appui des faces, absence de jeu sur goupille 624-1 |
| FS7 | Matière (à identifier : fonte/acier), présence de lubrification |
| FS8/FS9 | Cotes d'interface : ouverture de montage, goupille Ø .250", filets 1/4-20, 7/16-14, 3/8-16 |

## 5. Critères et niveaux cibles

| FS | Critère | Niveau cible / source |
|---|---|---|
| FS1 | Précision de positionnement des 5 blocs | ≤ ±0,001" (~±0,025 mm) — tech tip ST-6183 |
| FS2 | Dégagement des blocs pendant l'index | Sans contact — procédure fonctionnement |
| FS3 | Transmission d'effort came→levier | Effort à estimer ; galet/axe 5080-36/37 |
| FS4 | Rappel à la fermeture | 0,012" (~0,3 mm), contact côté angle d'abord |
| FS5 | Réglage | Excentrique ; broche 3 < +0,002" |
| FS6 | Jeu/tenue vibratoire | À définir (fréquence index ~2,5 index/s) |
| FS7 | Tenue environnement | Huile de coupe, copeaux, T° atelier — matière à identifier |
| FS8 | Interchangeabilité | Cotes interfaces identiques à l'original |
| FS9 | Montage | Goupille Ø .248/.250", filets 1/4-20, 7/16-14, 3/8-16 ; portée 90 % |

## 6. Hypothèses à lever (relevé fablab)

- Matière réelle (test aimant/étincelle/dureté)
- Composant traversant la lumière carrée (accès galet ? extension 5080-35-1 ?)
- Repère exact : 5080-34-1 seul ou ensemble -SA
- Effort de verrouillage réel (estimation ou mesure)
- État d'usure (bord de l'œillet irrégulier sur photos)
