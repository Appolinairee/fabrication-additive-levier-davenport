# Fiche de relevé — Levier de verrouillage (à remplir au fablab)

Préparation M4/M5. Chaque mesure est rattachée à une fonction (FS/FT) ou une contrainte (K#) — voir `analysis/functions.md` et `analysis/constraints-and-risks.md`.

## 1. Identification

- [ ] Repère lu sur la pièce (gravure/estampille) : 5080-34-1 ? -SA ? autre ?
- [ ] Photo d'ensemble + photo de la référence
- [ ] Date, nom du releveur, conditions (pièce montée/démontée)

## 2. Mesures dimensionnelles (pied à coulisse, 0,01 mm)

| Cote | Valeur (mm) | Instrument | FS/FT | Photo |
|---|---|---|---|---|
| Longueur hors tout | | | FT8.1 | |
| Largeur max | | | FT8.1 | |
| Épaisseur max / min | | | FT4.x | |
| Ø alésage pivot — patte circulaire (2 directions, ovalisation) | | | K4/K5, FT9.1 | |
| Ø axe galet / alésage galet | | | FT3.x | |
| Entraxe alésages principaux | | | FT8.1 | |
| **Bras de levier** : distance pivot → face de contact (moment) | | | K14, FT4.x | |
| Dimensions lumière carrée (L × l × épaisseur, profondeur) | | | FT8.1 | |
| Ø + profondeur œillet ; **Ø utile et circularité** (bord maté) | | | FT1.2 | |
| Position/Ø des ~4 taraudages visibles (1/4-20, 7/16-14, 3/8-16 + ? ) | | | K6–K8, FT9.1 | |
| Petit orifice paroi intérieure de la lumière (Ø, taraudé ?) | | | FT8.1 | |
| Relief/bossages : cotes principales | | | FT8.1 | |
| Jeu axial et radial au pivot (avec goupille si présente) | | | FT6.1 | |

## 3. Pesée et matière

- [ ] Masse (balance, g)
- [ ] Aimant : oui/non
- [ ] Étincelles (test sur meule, si possible) : couleur/forme
- [ ] Dureté (duromètre si disponible, sinon estimation)
- [ ] Matériau conclu : fonte / acier / autre → condition pour le modèle CAO

## 4. État d'usure et défauts

| Zone | Constat | Photo | Risque lié |
|---|---|---|---|
| Œillet : bord maté, bavures, déformation entrée de trou | | | FT1.2 contact — **défaut majeur** |
| Faces de contact (blocs + galet) : stries, rayures, frottement | | | K1/K2 précision |
| Alésage pivot : ovalisation, jeu | | | FT6.1 |
| Taraudages (~4 visibles) : filets | | | FT9.1 |
| Lumière : arêtes arrondies, rétentions, organe mobile ? | | | FT8.1 |
| Transitions : rayons de raccordement | | | FT4.3 |

## 5. Validation des fonctions (par FS/FT)

Pour chaque ligne de `FUNCTIONAL-ANALYSIS.md` : **confirmée / à corriger / manquante** + remarque.

| FS/FT | Verdict | Remarque |
|---|---|---|
| FS1 verrouillage/localisation | | |
| FS2 dégagement | | |
| FS3 transmission came→levier | | |
| FS4 report effort | | |
| FS5 réglage | | |
| FS6 vibrations | | |
| FS7 environnement | | |
| FS8 interchangeabilité | | |
| FS9 montage | | |

## 6. Photos à prendre

- [ ] Face avant / arrière / profil (repères visibles)
- [ ] Œillet + bord de contact (zoom)
- [ ] Lumière carrée (dans la lumière si possible)
- [ ] Alésage pivot + goupille si présente
- [ ] Chaque taraudage (filets visibles)
- [ ] Pièce en situation si possible (montée sur la machine)

## 7. Questions à trancher sur place

- Composant dans la lumière : organe mobile ? accès galet ? extension 5080-35-1 ? (4 taraudages l'entourent)
- Œillet : matage accidentel ou usure de service ? Le Ø utile est-il encore conforme ?
- Rôle exact de l'œillet (contact direct sur les blocs ? came ?)
- Effort de verrouillage : estimable (ressort ? came ? mesure si dynamomètre dispo)
- La pièce est-elle montée actuellement ? Si oui, relever les cotes **en situation**.
- Matériau : fonte ou acier moulé (test aimant/étincelle/dureté)
