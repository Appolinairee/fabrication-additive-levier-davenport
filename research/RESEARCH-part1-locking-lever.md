# Recherche — Pièce 1 : levier de verrouillage (Davenport Model B)

Deep research réalisée le 28/12/2026. Toutes les sources téléchargées sont dans `sources/`.

## 1. Identification de la pièce

Le slide Howmet la nomme **« Cam Lever – Locating »**, ≈ 15 cm, fonction : *verrouillage mécanique du barillet après chaque indexation, garantissant un positionnement précis des broches avant l'usinage*.

Dans la nomenclature officielle Davenport, deux références correspondent :

| N° | Nom officiel | Rôle |
|---|---|---|
| **5080-34-1** | LOCATING LEVER | Bras de levier principal qui verrouille/localise la tête tournante |
| **5080-35-1** | CAM LEVER - LOCATING | Extension du levier de localisation (« Locating Lever Extension » selon le tech tip d'installation) |
| 5080-34-1-SA | LOCATING LEVER ASSEMBLY KIT | Version retrofit avec roulements à aiguilles (bulletin 624-2-SA, 2018) |

La pièce photographiée (~15 cm, alésage, œillet, lumière, taraudage) est **très probablement le levier principal 5080-34-1** (ou l'ensemble -SA) — pas la petite extension. La certitude exige le plan officiel (Parts List Book, p.5) ou le repère exact demandé à Howmet.

### Pièces associées (nomenclature officielle)

| N° | Désignation | N° | Désignation |
|---|---|---|---|
| 624-1 | LOCATING LEVER STUD (goupille molle Ø .250") | 5080-196 / -RM | LOCATING LEVER ECC BUSHING (bague excentrique) |
| 624-2-SA | Needle Bearing Stud Assembly | 5080-36 / 5080-37 | LOCATING LEVER ROLL / ROLL PIN (galet / axe) |
| 5080-35-1-S | CAM LEVER SCREW | 5080-35-SB / -SS | BUSHING SCREW / SOCKET SCREW 7/16-14 |
| 5080-201 | CAM LEVER SUPPORT BRACKET | 5080-215 | CAM LEVER BLOCK STUD |
| 5080-75-1 | LOCATING & CLAMPING CAM | 729 / 724-1…5 | LEVER BLOCK / LOCATING BLOCKS (blocs sur barillet) |
| 8-SA / 8-SA-OS | REVOLVING HEAD (Ø ~8,79") | 9-27 | STATIONARY HEAD |

La pièce 2 du projet (« support de barillet », ≈ 30 cm) = **MB-380-2 / 5080-380-7 REV HEAD SUPPORT RING**.

## 2. Fonction documentée et spécifications

- Verrouille et localise la **tête tournante** après chaque indexation Geneva (~0,4 s → ~8 600 cycles/heure).
- Les 5 blocs de localisation (724-1…5) doivent tomber à **±0,001" (~±0,025 mm)** les uns des autres (procédure tech tip ST-6183).
- Le levier doit **dégager les blocs pendant l'index**, puis venir en contact **côté angle d'abord** avec **0,012" (~0,3 mm) de rappel** à la fermeture (blog maintenance OEM).
- Réglage : la bague excentrique 5080-196 positionne le levier pour que la broche 3 soit < **+0,002"**.
- Procédure d'installation (TT-5080-34-1, OCR du PDF scanné) : mesurer l'ouverture de montage au planer gauge ; faces portées au bleu jusqu'à **90 % de bearing** ; trou de goupille **Ø .248" (~6,3 mm)** sur ~1/2" de profondeur, soft pin **Ø .250"** ; filets **1/4-20 × 1/2"** (réf. 834-10-8), **7/16-14** pour la vis de bague, **3/8-16** taraudé traversant pour l'excentrique.
- Maintenance mensuelle officielle : vérifier que le levier verrouille correctement et que le galet tourne ; surveiller une torsion de l'arbre de cames avant.
- Bulletin **5134-1 (roue Geneva)** : l'usure du coussinet bronze provoque une indexation irrégulière → **cause n°1 des crashs de tête tournante** (côtes fissurées, démontage majeur) ; les roulements à aiguilles durent ~10× plus longtemps. Le levier de localisation souffre de la même famille d'usure (coussinets bronze → réglages répétés, « pick-up »/grippage, variation d'index).

### Contexte machine

- **Davenport Model B** : tour automatique multibroche 5 broches, breveté 1902, **toujours fabriqué** par Brinkman Products (Rochester NY). 10 hp, broches 500–4 500 tr/min, entraînement par cames (9 cames), ~3 000 lb.
- Machine d'occasion : ~10 k$ (1971, partiel) à ~37,5 k$ (1996 reconditionné) → un crash de tête = coût et arrêt majeurs ; la fonction de verrouillage est critique.
- **Important** : la pièce n'est **pas obsolète** — l'OEM vend le kit 5080-34-1-SA dans le monde entier. L'argument AM doit donc porter sur **délai, coût unitaire et logistique Maroc**, pas sur l'indisponibilité.

## 3. Ce que ça apporte au projet

1. **Analyse fonctionnelle** : fonction exacte connue (verrouillage/localisation après index), organes en contact identifiés (cames, galets, blocs, excentrique), tolérances de réglage documentées (±0,001", +0,002", rappel 0,012"). La « lumière carrée » du modèle CAO est probablement un espace d'accès/galet ou l'extension 5080-35-1 → à confirmer sur machine.
2. **Rétro-conception** : les interfaces sont identifiées → le tableau de relevé C1–C15 peut être pré-rempli (trou de goupille Ø .248/.250", filets 1/4-20, 7/16-14, 3/8-16, portée 90 %). Restent à mesurer : Ø alésages, entraxes, cotes de la lumière, épaisseurs, matière.
3. **Variantes** : le retrofit OEM roulements à aiguilles (624-2-SA) est un précédent officiel de modernisation de ce sous-ensemble → la variante B peut viser « équivalent OEM ou supérieur » (réglage intégré, allègement, transitions douces sur le chemin de verrouillage).
4. **Étude économique** : comparer prix OEM (devis à demander) + fret/douane US vs impression AM locale. Repère marché LPBF ~3,5–10 €/cm³ ; pièce ≈ 67 cm³ → ordre de grandeur ~500–900 €/pièce avant reprise d'usinage — à valider avec des fournisseurs marocains.
5. **DFAM** : la forme actuelle porte des bossages et rayons dictés par la fonderie ; l'AM libère les transitions là où les efforts cycliques de verrouillage s'appliquent.

## 4. Ce qui manque / actions manuelles

- **Plan cotation** : Parts List Book Model B p.5 (scan 23 Mo, vintagemachinery.org — injoignable lors du téléchargement) ou manual opérateur 1983 (~80–93 $). Alternatives : portail client Davenport, Hye-Tech, ISMS — demander le plan 5080-34-1.
- **Devis** : ISMS, Hye-Tech, SettersTools (galet/axe seuls), distributeur Davenport.
- **Sur site** : relevé physique C1–C15, identification matière (aimant/étincelle/dureté), documentation de l'usure, estimation de l'effort de verrouillage.

## 5. Sources

`research/sources/` :
- `davenport/` — 15 PDF OEM : 11 tech tips, machine condition checklist, bulletins 624-2-SA et 5134-1, World of Attachments.
- `parts-catalogs/` — nomenclature complète (120 p., Turning Concepts) + page catalogue ISMS.
- `am-economics/` — white papers GE Additive (fuel nozzle LEAP : −95 % stock, −30 % coût, ×5 durée de vie).
- `forums/` — articles maintenance/têtes Davenport + « Davenport Dinosaurs » (machine toujours produite et en service).

Références externes : davenportmachine.com, hyetech.com, internationalscrew.com, setterstools.com, graffpinkert.com, swistek.com, lathes.co.uk, astrela3d.eu, dpsd.ma, 3dware.ma, dssf.fr, medias24.com (Thales 3D Maroc).
