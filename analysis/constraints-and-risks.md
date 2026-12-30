# Contraintes & risques — Levier de verrouillage (Davenport Model B)

Livrable M3 (brouillon interne pour confrontation). Sources : `research/part1-locking-lever.md`, `research/sources/davenport/` (tech tips, bulletins), photos `part-1/photos/`.

## 1. Contraintes

### 1.1 Contraintes d'interface (intouchables — toute variante doit les respecter)

| # | Contrainte | Valeur / exigence | Source | Fonction |
|---|---|---|---|---|
| K1 | Précision de localisation | 5 blocs à ±0,001" (~±0,025 mm) les uns des autres | Tech tip ST-6183 | FS1, FT1.3 |
| K2 | Rappel à la fermeture | 0,012" (~0,3 mm), contact côté angle d'abord | Blog maintenance OEM | FS1, FT1.2 |
| K3 | Réglage de position | Broche 3 < +0,002" via excentrique 5080-196 | Procédure installation | FS5, FT5.3 |
| K4 | Perçage goupille | Ø .248" (~6,3 mm) sur ~1/2" de profondeur | TT-5080-34-1 | FT9.1 |
| K5 | Goupille | Soft pin Ø .250" (624-1) — jeu de montage | Nomenclature + procédure | FT9.1 |
| K6 | Filetage excentrique | 3/8-16 taraudé traversant | TT-5080-34-1 | FS5, FT5.1 |
| K7 | Filetage vis de bague | 7/16-14 | Nomenclature (5080-35-SB) | FT9.1 |
| K8 | Filetage fixation | 1/4-20 × 1/2" (réf. 834-10-8) | TT-5080-34-1 | FT9.1 |
| K9 | Portée d'appui | 90 % de bearing au bleu (rodage) | TT-5080-34-1 | FT4.2, FT9.2 |
| K10 | Dégagement | Blocs dégagés pendant toute la course d'index | Procédure fonctionnement | FS2, FT2.2 |
| K11 | Ouverture de montage | Cote mesurée au planer gauge | TT-5080-34-1 | FT8.1 |
| K12 | Interchangeabilité | Se monte sur la machine existante sans retouche | FS8/FS9 | Toutes |

### 1.2 Contraintes de performance et d'environnement

| # | Contrainte | Valeur / exigence | Source | Fonction |
|---|---|---|---|---|
| K13 | Matière | Inconnue : fonte ou acier — à identifier (aimant/étincelle/dureté) | — | FT7.x |
| K14 | Effort de verrouillage | Inconnu : à estimer (index 0,4 s → ~8 600 cycles/h) | — | FS4, FT4.x |
| K15 | Cadence | ~8 600 index/h → ~24 M cycles/an en continu | Specs Model B | FS6, FS4 |
| K16 | Encombrement | ≈ 150 mm (slide Howmet) — le levier doit rester dans l'espace du mécanisme | Slide Howmet | FT8.1 |
| K17 | Chemin de contact came/levier | Doit recevoir le galet 5080-36/axe 5080-37 sans modification | Nomenclature | FT2.1, FT3.x |
| K18 | Réglage sans outillage lourd | Excentrique accessible, lecture au comparateur | Procédure installation | FT5.x |

## 2. Risques de défaillance

| Mode de défaillance | Fonction menacée | Mécanisme | Gravité si survient |
|---|---|---|---|
| Usure de la face de contact / coussinet | FS1, FT1.2–1.3 | Perte de rappel, dérive de position → index erroné | **Critique** — bulletin 5134-1 : usure coussinet = cause n°1 des crashs de tête (côtes fissurées, démontage majeur) |
| Ovalisation de l'alésage pivot | FS6, FT6.1 | Jeu au pivot → flottement sous charge | Élevé — répétabilité de position menacée |
| Fatigue du bras | FS4, FT4.1 | Cycles de flexion à chaque index (~24 M/an) → fissure | Élevé — rupture = arrêt machine |
| Impact à l'engagement | FT3.2, FT1.2 | À-coups came/levier à chaque cycle → usure localisée, écaillage | Moyen — amorce les usures |
| Grippage huile/copeaux sur contact | FS1, FS7 | Rappel non atteint, blocage du levier | Moyen |
| Desserrage / usure goupille 624-1 | FS9, FT9.1 | Jeu, cliquetis, désolidarisation | Moyen |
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
- Le retrofit OEM roulements à aiguilles (624-2-SA, bulletin 2018) valide la direction « améliorer le contact came/levier » : la variante B peut viser « équivalent OEM ou supérieur ».
- Toute variante doit être **imprimable puis usinable** : alésages, filets et faces de contact reprennent les cotes d'interface après reprise d'usinage.
