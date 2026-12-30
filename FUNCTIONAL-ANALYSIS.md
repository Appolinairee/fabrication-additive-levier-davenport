# Analyse fonctionnelle — Levier de verrouillage (locating lever, Davenport Model B)

**Statut** : première passe — déduite de la documentation OEM et des photos. À valider et corriger sur la pièce réelle (voir `PLAN.md`, étape 1).

Méthode : bête à cornes → pieuvre (interacteurs) → fonctions de service → fonctions techniques. Sources : `research/part1-locking-lever.md`, nomenclature OEM, tech tips Davenport.

## 1. Bête à cornes (besoin)

- **À qui** : la machine Davenport Model B (et indirectement l'opérateur/maintenance)
- **Sur quoi** : le barillet (tête tournante 8-SA) et son système d'indexation
- **Dans quel but** : verrouiller et localiser le barillet après chaque indexation, pour que les broches soient positionnées avec précision avant usinage — malgré vibrations, huile et cadence (~8 600 index/h)
- **Validation du besoin** : la pièce est au catalogue OEM (non obsolète) → le besoin de rechange relève de la maintenance de la machine.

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

## 4. Analyse fonctionnelle technique (AFT)

Décomposition des fonctions de service en **fonctions techniques internes** — ce que la pièce/le mécanisme doit faire techniquement, indépendamment de la solution constructive. Règle : verbe + complément, interne au système, pas de technologie nommée.

### FS1 — Verrouiller et localiser la tête tournante après indexation

| FT | Fonction technique |
|---|---|
| FT1.1 | Recevoir l'ordre de verrouillage de la came |
| FT1.2 | Engager le contact avec les blocs de localisation |
| FT1.3 | Reporter l'effort de verrouillage sur les 5 blocs simultanément |
| FT1.4 | Maintenir la position pendant l'usinage (pas de desserrage) |
| FT1.5 | Libérer la tête en fin de cycle pour le prochain index |

### FS2 — Dégager les blocs pendant la rotation

| FT | Fonction technique |
|---|---|
| FT2.1 | Suivre la came sur toute la course d'index |
| FT2.2 | Occuper une position à l'écart des blocs pendant la rotation |
| FT2.3 | Revenir en position de verrouillage à la fin de course |

### FS3 — Transmettre l'effort came → levier

| FT | Fonction technique |
|---|---|
| FT3.1 | Convertir le mouvement de rotation de la came en basculement du levier |
| FT3.2 | Absorber les à-coups d'engagement/dégagement |
| FT3.3 | Limiter l'usure du contact came/levier |

### FS4 — Reporter l'effort sur les blocs sans se déformer

| FT | Fonction technique |
|---|---|
| FT4.1 | Diffuser l'effort dans la structure du levier |
| FT4.2 | Conserver la géométrie des faces de contact |
| FT4.3 | Éviter la flexion parasite du bras |

### FS5 — Permettre le réglage

| FT | Fonction technique |
|---|---|
| FT5.1 | Autoriser un déplacement de réglage en position montée |
| FT5.2 | Verrouiller le réglage une fois obtenu |
| FT5.3 | Rendre le réglage mesurable |

### FS6/FS7 — Tenue vibratoire et environnementale

| FT | Fonction technique |
|---|---|
| FT6.1 | Résister aux vibrations sans jeu au pivot |
| FT6.2 | Éviter les résonances propres du bras |
| FT7.1 | Résister à l'huile de coupe et aux copeaux |
| FT7.2 | Tenir la température d'atelier |

### FS8/FS9 — Interchangeabilité et montage

| FT | Fonction technique |
|---|---|
| FT8.1 | Respecter les cotes d'interface (ouverture, entraxe, blocs) |
| FT8.2 | Respecter les ajustements fonctionnels |
| FT9.1 | Se monter avec la goupille et les vis existantes |
| FT9.2 | Se régler sur la machine sans retouche |

## 5. Solutions techniques actuelles (constat, post-AFT)

| FT | Solution observée (nomenclature/photos) |
|---|---|
| FT1.2/1.3 | Bras + face de contact usinée ; rappel par géométrie du levier |
| FT2.1 | Galet 5080-36/axe 5080-37 roulant sur la came 5080-75-1 |
| FT3.x | Came sur arbre 5080-69/75-1, entraînée par la distribution |
| FT5.x | Bague excentrique 5080-196 + vis de blocage |
| FT9.x | Goupille 624-1, filets documentés (procédure installation) |

→ Cette table est le pont vers la **rétro-conception** : chaque FT doit être retrouvée dans le modèle A0 et vérifiable sur la pièce réelle.

## 6. Hypothèses à lever (relevé fablab)

Confirmé par photos (`analysis/photo-observations.md`) :
- Pièce **moulée** (fonte ou acier moulé probable) — test à faire
- Œillet : **bord maté + bavures + déformation** de l'entrée de trou — défaut majeur
- ~4 taraudages visibles autour de la lumière carrée ; organe mobile probable à l'intérieur
- Faces de contact : stries d'usinage + rayures de frottement ; pas de bleu identifiable

Reste à lever physiquement :
- Repère exact : 5080-34-1 seul ou ensemble -SA
- Rôle exact de l'œillet et du composant dans la lumière
- Effort de verrouillage réel (estimation ou mesure)
- Toutes les cotes (aucune mesurée à ce jour)
