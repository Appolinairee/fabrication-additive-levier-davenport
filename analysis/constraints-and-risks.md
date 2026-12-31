# Contraintes & risques — Cam Lever « Locating » (Davenport Model B)

> **⚠ Révision d'identification** : pièce probablement = **5080-35-1** (extension), pas le 5080-34-1. Les contraintes issues de TT-5080-34-1 (K1–K12, K19–K23 : bearing 90 %, excentrique 5080-196, goupille 624-1, filets, réglage broche 3) **appartiennent vraisemblablement au levier principal** — conservées comme contexte système, leur attribution à la pièce étudiée est suspendue jusqu'au relevé. Les contraintes propres au cam lever : filets d'assemblage sur le levier (socket screw 7/14, cam lever screw, bushing screw), interface galet/axe 5080-36/37, effort transmis came → levier.

Livrable M3 (brouillon interne pour confrontation). Sources : `research/part1-locking-lever.md`, `research/sources/davenport/` (tech tips, bulletins), photos `part-1/photos/`.

## 1. Contraintes

### 1.1 Contraintes d'interface (intouchables — toute variante doit les respecter)

> **⚠ Attribution** : K1–K12 proviennent de TT-5080-34-1 et décrivent le **levier principal** (et le système). Si notre pièce = 5080-35-1, les filets 1/4-24 / 7/16-14 / 3/8-16 sont taraudés dans le levier principal et **traversent** notre pièce — nos trous correspondants sont des **traversants**, pas des taraudages. Seules K12 (interchangeabilité) et les cotes d'enveloppe s'appliquent directement.

| # | Contrainte | Valeur / exigence | Source | Fonction |
|---|---|---|---|---|
| K1 | Précision de localisation | 5 blocs à ±0,001" (~±0,025 mm) les uns des autres | Tech tip ST-6183 | FS1, FT1.3 |
| K2 | Rappel à la fermeture | 0,012" (~0,3 mm), contact côté angle d'abord | Blog maintenance OEM | FS1, FT1.2 |
| K3 | Réglage de position | Broche 3 < +0,002" via excentrique 5080-196 | Procédure installation | FS5, FT5.3 |
| K4 | Perçage goupille | Ø .248" (~6,3 mm) sur ~**3/4"** de profondeur | TT-5080-34-1 (OCR) | FT9.1 |
| K5 | Goupille | Soft pin Ø .250" (624-1) — jeu de montage | Nomenclature + procédure | FT9.1 |
| K6 | Filetage excentrique | 3/8-16 taraudé traversant — **dans le levier principal**, vis traversant l'extension | TT-5080-34-1 | FS5, FT5.1 |
| K7 | Filetage vis de bague | 7/16-14 (set screw 5080-35-SS) — taraudé dans le levier principal, traverse notre pièce | TT-5080-34-1 | FT9.1 |
| K8 | Filetage fixation | 1/4-24 × 1/2" (834-10-8, OCR confirmé) — taraudé dans le levier principal, traverse notre pièce | TT-5080-34-1 | FT9.1 |
| K9 | Portée d'appui | ~90 % de bearing **au bleu sur les faces latérales dans l'ouverture du bâti** | TT-5080-34-1 | FT4.2, FT9.2 |
| K10 | Dégagement | Blocs dégagés pendant toute la course d'index | Procédure fonctionnement | FS2, FT2.2 |
| K11 | Ouverture de montage | Cote mesurée au planer gauge | TT-5080-34-1 | FT8.1 |
| K12 | Interchangeabilité | Se monte sur la machine existante sans retouche | FS8/FS9 | Toutes |

### 1.2 Contraintes de performance et d'environnement

| # | Contrainte | Valeur / exigence | Source | Fonction |
|---|---|---|---|---|
| K13 | Matière | Inconnue : fonte ou acier — à identifier (aimant/étincelle/dureté) | — | FT7.x |
| K14 | Effort transmis came → levier | Inconnu : à estimer (index+avance 0,4 s constant ; débit exemple 75 p/min) | — | FS4, FT4.x |
| K15 | Cadence | Index+avance **0,4 s constant** (catalogue World-of-Attachments ; 0,3 s nouveau servo) ; débit documenté **75 pièces/min** (exemple laiton 8 filets) → borne haute ~39 M cycles/an en continu ; cycle complet non documenté | World-of-Attachments.pdf | FS6, FS4 |
| K16 | Encombrement | ≈ 150 mm (slide Howmet) — le levier doit rester dans l'espace du mécanisme | Slide Howmet | FT8.1 |
| K17 | Chemin de contact came/levier | Doit recevoir le galet 5080-36/axe 5080-37 sans modification | Nomenclature | FT2.1, FT3.x |
| K18 | Réglage sans outillage lourd | Excentrique accessible, lecture au comparateur | Procédure installation | FT5.x |
| K19 | Excentrique ajusté par rectification | Bague 5080-196 rectifiée .002" sur rectifieuse pour épouser l'ouverture bâti | TT-5080-34-1 | FS5, FT5.1 |
| K20 | Pression du galet réglable | « Set roll pressure » — effort de verrouillage ajustable sur machine | TT-5080-34-1 | FS4, FT4.x |
| K21 | Contrôle spindles 3 et 5 | Position vérifiée au comparateur lors du réglage | TT-5080-34-1 | FS5, FT5.3 |
| K22 | Jeu bloc/levier | « Proper clearance between locating block and the lever » — valeur à relever | Checklist machine, item 4 | FS1, FT1.2 |
| K23 | Pivot = stud en coussinets | Stud 624-1 dans coussinets bronze usables → index variable, pick-up, grippe ; kit OEM 624-2-SA = roulements à aiguilles préchargés jeu nul | Bulletin 624-2-SA | FS6, FT6.1 |

## 2. Risques de défaillance

| Mode de défaillance | Fonction menacée | Mécanisme | Gravité si survient |
|---|---|---|---|
| Usure de la face de contact / coussinet | FS1, FT1.2–1.3 | Perte de rappel, dérive de position → index erroné | **Critique** — bulletin 5134-1 : usure coussinet = cause n°1 des crashs de tête (côtes fissurées, démontage majeur) |
| Ovalisation de l'alésage pivot | FS6, FT6.1 | Jeu au pivot → flottement sous charge | Élevé — répétabilité de position menacée |
| Fatigue du bras | FS4, FT4.1 | Cycles de flexion à chaque index (borne haute ~39 M/an en continu, hypothèse) → fissure | Élevé — rupture = arrêt machine |
| Impact à l'engagement | FT3.2, FT1.2 | À-coups came/levier à chaque cycle → usure localisée, écaillage | Moyen — amorce les usures |
| Grippage huile/copeaux sur contact | FS1, FS7 | Rappel non atteint, blocage du levier | Moyen |
| Desserrage / usure goupille 624-1 | FS9, FT9.1 | Jeu, cliquetis, désolidarisation | Moyen |
| **Usure des coussinets du pivot (stud 624-1)** | FS1, FS6, FT6.1 | Index variable, « pick-up », grippe du levier — **documenté OEM** : le kit 624-2-SA (roulements à aiguilles, jeu nul, préchargé) existe précisément pour ça | **Élevé** — cause d'indisponibilité connue, upgrade OEM disponible |
| Déréglage de l'excentrique | FS5, FT5.2 | Dérive de la position de verrouillage | Faible (vis de blocage) |
| Corrosion par huile de coupe | FS7, FT7.1 | Piqûres sur faces de contact | Moyen |
| Concentration de contrainte aux rayons | FT4.1, FT4.3 | Rayons de fonderie insuffisants → amorce de fissure | Moyen — observable sur la pièce |
| Torsion de l'arbre de came | FS3, FT3.x | Point de contrôle maintenance mensuelle officiel | Faible (hors pièce) |

## 3. Défauts à relever (confirmés photos — voir `photo-observations.md`)

- **Œillet — défaut majeur** : bord écrasé, bavures relevées, déformation entamant l'entrée du trou (matage ou intervention mécanique ?) → contrôler diamètre utile et circularité au relevé
- **Faces de contact** : stries d'usinage + rayures + traces de frottement ; pas de bleu identifiable → vérifier la portée réelle au montage
- **Alésages** : ovalisation, jeu avec la goupille .250"
- **Lumière carrée** : arêtes intérieures arrondies, fond épais — rôle exact à identifier (organe mobile ? taraudages la traversent)
- **Taraudages** : 4 au moins visibles (grand Ø branche lumière, vertical fond, petit latéral œillet, + paroi intérieure incertaine) → état des filets au relevé
- **Transitions** : rayons de raccordement (concentration de contrainte, FT4.3)
- **Matière** : aspect granuleux foncé → fonte ou acier moulé probable → test aimant/étincelle/dureté

## 4. Conséquences pour les variantes

- **Variante A (réplique)** : restaurer les surfaces de contact (usure = risque n°1), respecter K4–K12 à l'identique, matière équivalente ou supérieure.
- **Variante B (DfAM)** : peut corriger les faiblesses — rayons de transition sur le chemin de charge, suppression des zones de rétention huile/copeaux, allègement — **sans** casser K1–K3, K10–K12 ni K17 (interfaces came/blocs intouchables).
- Le retrofit OEM **624-2-SA** (roulements à aiguilles préchargés jeu nul sur le pivot stud) est un précédent officiel direct : la variante B peut viser « équivalent OEM ou supérieur » — ex. intégrer des bagues/roulements dans la géométrie imprimée.
- Toute variante doit être **imprimable puis usinable** : alésages, filets et faces de contact reprennent les cotes d'interface après reprise d'usinage.
