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

**Identification révisée (31/12) : la pièce photographiée est très probablement le 5080-35-1 « CAM LEVER - LOCATING » (l'extension), pas le 5080-34-1.**

Indices concordants :

1. **Le slide Howmet la nomme littéralement « Cam Lever – Locating »** — désignation exacte du 5080-35-1 dans la nomenclature (`howmet/Howmet_Impression_3D_Davenport.pptx`, slide 4).
2. **Photos de référence eBay** (`research/reference-5080-35-1/`, annonce 5080-35-1) : le levier allongé à fenêtre de l'annonce a **la même topologie** que notre pièce — petit alésage une extrémité, grand alésage l'autre, grande fenêtre centrale arrondie, bossages, taraudages. Seule différence : l'élément rapporté (galet 5080-36 / axe 5080-37) est absent ou endommagé sur notre pièce — cohérent avec l'œillet maté observé.
3. **Position sur machine** (photo Howmet WA0028) : pièce allongée entre le tambour à came et le grand organe articulé = rôle d'extension porte-galet.
4. **Visserie** : le 5080-35-1 a ses propres fixations (cam lever screw 5080-35-1-S, bushing screw 5080-35-SB, socket screw 7/16-14 5080-35-SS) — compatible avec les ~4-5 taraudages observés.

Conséquence : la fonction « verrouillage du barillet » du slide est **systémique** (came → extension → levier principal → blocs) ; notre pièce est le maillon came→levier, pas le verrou proprement dit. Les contraintes propres au 5080-34-1 (bearing 90 %, excentrique 5080-196, pin .248") sont **à réattribuer** — le relevé doit vérifier lesquelles s'appliquent à notre pièce. Confirmation définitive : repère gravé sur la pièce ou réponse Howmet.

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

> **⚠ Attribution révisée** : sous l'hypothèse 5080-35-1 (dominante), les spécifications ci-dessous (réglage excentrique, bearing 90 %, goupille 624-1, rappel 0,012", effort de verrouillage des blocs) décrivent le **système** et le **levier principal 5080-34-1**, pas nécessairement notre pièce. Elles restent le contexte fonctionnel ; les contraintes propres au cam lever = filets d'assemblage (7/16-14 socket screw, cam lever screw, bushing screw), interface galet/axe 5080-36/37, effort transmis came → levier. À revalider au relevé.

- Verrouille et localise la **tête tournante** après chaque indexation Geneva (index+avance **0,4 s constant**, catalogue World-of-Attachments ; 0,3 s sur le nouveau servo ; débit exemple 75 pièces/min) — fonction **systémique** du mécanisme de localisation (came → extension → levier principal → blocs).
- Les 5 blocs de localisation (724-1…5) doivent tomber à **±0,001" (~±0,025 mm)** les uns des autres (procédure tech tip ST-6183).
- Le levier doit **dégager les blocs pendant l'index**, puis venir en contact **côté angle d'abord** avec **0,012" (~0,3 mm) de rappel** à la fermeture (blog maintenance OEM).
- Réglage : la bague excentrique 5080-196 positionne le levier pour que la broche 3 soit < **+0,002"**.
- Procédure d'installation (TT-5080-34-1, OCR du PDF scanné) : mesurer l'ouverture de montage au planer gauge ; faces portées au bleu jusqu'à **90 % de bearing** ; trou de goupille **Ø .248" (~6,3 mm)** sur ~1/2" de profondeur, soft pin **Ø .250"** ; filets **1/4-24 × 1/2"** (réf. 834-10-8, OCR confirmé), **7/16-14** pour la vis de bague, **3/8-16** taraudé traversant pour l'excentrique — **tous taraudés dans le levier principal ; sur notre pièce (si extension) ce sont des trous de passage**.
- Maintenance mensuelle officielle : vérifier que le levier verrouille correctement et que le galet tourne ; surveiller une torsion de l'arbre de cames avant.
- Bulletin **5134-1 (roue Geneva)** : l'usure du coussinet bronze provoque une indexation irrégulière → **cause n°1 des crashs de tête tournante** (côtes fissurées, démontage majeur) ; les roulements à aiguilles durent ~10× plus longtemps. Le levier de localisation souffre de la même famille d'usure (coussinets bronze → réglages répétés, « pick-up »/grippage, variation d'index).

### Contexte machine

- **Davenport Model B** : tour automatique multibroche 5 broches, breveté 1902, **toujours fabriqué** par Brinkman Products (Rochester NY). 10 hp, broches 500–4 500 tr/min, entraînement par cames (9 cames), ~3 000 lb.
- Machine d'occasion : ~10 k$ (1971, partiel) à ~37,5 k$ (1996 reconditionné) → un crash de tête = coût et arrêt majeurs ; la fonction de verrouillage est critique.
- **Important** : la pièce n'est **pas obsolète** — l'OEM vend le 5080-35-1 (annonce eBay, `reference-5080-35-1/`) et le kit 5080-34-1-SA dans le monde entier. L'argument AM doit donc porter sur **délai, coût unitaire et logistique Maroc**, pas sur l'indisponibilité.

## 3. Ce que ça apporte au projet

1. **Analyse fonctionnelle** : fonction exacte connue (verrouillage/localisation après index), organes en contact identifiés (cames, galets, blocs, excentrique), tolérances de réglage documentées (±0,001", +0,002", rappel 0,012"). La « lumière carrée » du modèle CAO est probablement un espace d'accès/galet ou l'extension 5080-35-1 → à confirmer sur machine.
2. **Rétro-conception** : les interfaces sont identifiées → le tableau de relevé C1–C15 peut être pré-rempli (trou de goupille Ø .248/.250" (~3/4" de profondeur), filets 1/4-24, 7/16-14, 3/8-16, portée 90 %). Restent à mesurer : Ø alésages, entraxes, cotes de la lumière, épaisseurs, matière.
3. **Variantes** : le retrofit OEM roulements à aiguilles (624-2-SA) est un précédent officiel de modernisation de ce sous-ensemble → la variante B peut viser « équivalent OEM ou supérieur » (réglage intégré, allègement, transitions douces sur le chemin de verrouillage).
4. **Étude économique** : comparer prix OEM (devis à demander) + fret/douane US vs impression AM locale. Repère marché LPBF ~3,5–10 €/cm³ ; pièce ≈ 67 cm³ → ordre de grandeur ~500–900 €/pièce avant reprise d'usinage — à valider avec des fournisseurs marocains.
5. **DFAM** : la forme actuelle porte des bossages et rayons dictés par la fonderie ; l'AM libère les transitions là où les efforts cycliques de verrouillage s'appliquent.

## 4. Ce qui manque / actions manuelles

- **Plan cotation** : Parts List Book Model B p.5 (scan 23 Mo, vintagemachinery.org — injoignable lors du téléchargement) ou manual opérateur 1983 (~80–93 $). Alternatives : portail client Davenport, Hye-Tech, ISMS — demander le plan **5080-35-1** (et 5080-34-1 pour le levier principal, qui nous manque aussi).
- **Devis** : ISMS, Hye-Tech, SettersTools (galet/axe seuls), distributeur Davenport.
- **Sur site** : relevé physique C1–C15, **repère gravé (5080-35-1 vs 5080-34-1)**, identification matière (aimant/étincelle/dureté), documentation de l'usure, estimation de l'effort transmis came → levier.

## 5. Sources

### `sources/davenport/` — PDFs officiels Davenport Machine (davenportmachine.com)

| Fichier | Contenu | URL source |
|---|---|---|
| `TT-5080-34-1-installation-locating-lever.pdf` | **Procédure d'installation du levier** (scan) | https://www.davenportmachine.com/wp-content/uploads/TT-5080-34-1-installation-locating-lever.pdf |
| `TT-5080-34-1-installation-locating-lever-OCR.txt` | Transcription intégrale de la procédure (codex, 30/12) | idem — issues clés : ouverture bâti + portée 90 % faces latérales, excentrique rectifié .002", extension 5080-35-1 porte le galet, **roll pressure réglable**, broches 3 et 5 contrôlées |
| `TT-check-locating-block.pdf` | Contrôle des blocs de localisation ±0,001" | https://www.davenportmachine.com/wp-content/uploads/TT-check-locating-block.pdf |
| `Needle-Bearing-624-2-SA-1.pdf` | Bulletin : levier avec roulements à aiguilles (upgrade OEM) | https://www.davenportmachine.com/wp-content/uploads/Needle-Bearing-624-2-SA-1.pdf |
| `5134-1-geneva-motion-star-wheel.pdf` | Bulletin : roue Geneva, usure coussinets → crashs | https://www.davenportmachine.com/wp-content/uploads/5134-1-geneva-motion-star-wheel.pdf |
| `machine-condition-checklist-final.pdf` | Checklist état machine (item 4 = tête/levier) | https://www.davenportmachine.com/wp-content/uploads/machine-condition-checklist-final.pdf |
| `World-of-Attachments.pdf` | Catalogue des attachments + specs Model B | https://www.davenportmachine.com/wp-content/uploads/World-of-Attachments.pdf |
| `TT-5133-revolving-head-gear.pdf` | Tech tip : roue dentée tête tournante | https://www.davenportmachine.com/wp-content/uploads/TT-5133-revolving-head-gear.pdf |
| `TT-adjusting-clutch.pdf` | Tech tip : réglage embrayage | https://www.davenportmachine.com/wp-content/uploads/TT-adjusting-clutch.pdf |
| `TT-cross-slide-installation.pdf` | Tech tip : crosses slides | https://www.davenportmachine.com/wp-content/uploads/TT-cross-slide-installation.pdf |
| `TT-removing-threading-without-pulley.pdf` | Tech tip : filetage | https://www.davenportmachine.com/wp-content/uploads/TT-removing-threading-without-pulley.pdf |
| `TT-fitting-slotter-spindle.pdf` | Tech tip : broche slotter | https://www.davenportmachine.com/wp-content/uploads/TT-fitting-slotter-spindle.pdf |
| `TT-rollaway-clutch-fit.pdf` | Tech tip : embrayage rollaway | https://www.davenportmachine.com/wp-content/uploads/TT-rollaway-clutch-fit.pdf |
| `TT-slotter-inspection.pdf` | Tech tip : inspection slotter | https://www.davenportmachine.com/wp-content/uploads/TT-slotter-inspection.pdf |
| `TT-spindle-breakin-procedure.pdf` | Tech tip : rodage broches | https://www.davenportmachine.com/wp-content/uploads/TT-spindle-breakin-procedure.pdf |
| `barrel-chuck-advantages.pdf` | Tech tip : chucking barillet | https://www.davenportmachine.com/wp-content/uploads/barrel-chuck-advantages.pdf |

### `sources/parts-catalogs/`

| Fichier | Contenu | URL source |
|---|---|---|
| `davenport_part_list_turningconcepts.pdf` (+ `.txt` extrait le 31/12) | Nomenclature complète Model B (120 p.) — page 74 : 5080-34-1 LOCATING LEVER, 5080-35-1 CAM LEVER - LOCATING, accessoires. Texte seul, pas de dessins | https://turningconcepts.com/wp-content/uploads/2020/01/davenport_part_list.xlsx_-_sheet1-1.pdf |
| `internationalscrew_davenport_catalog.html` | Catalogue après-vente ISMS | https://www.internationalscrew.com/html/davenport_automatic_catalog.htm |

### `sources/am-economics/`

| Fichier | Contenu | URL source |
|---|---|---|
| `GE_path_to_production_whitepaper.pdf` | GE Additive : retour d'expérience production AM | https://go.additive.ge.com/rs/706-JIU-273/images/GE%20Additive_Path%20to%20Production_White%20paper_Final.pdf |
| `GE_journey_AM_whitepaper.pdf` | GE Additive : cas d'usage AM aéro | https://go.additive.ge.com/rs/706-JIU-273/images/GE_JourneyAM_WP_FINAL.pdf |
| `GE_aerospace_brochure.pdf` | Brochure GE Aerospace AM/MRO | https://3dprint.com/wp-content/uploads/2022/03/GE_Aerospace_Brochure.pdf |

### `sources/forums/` — pages web sauvegardées

| Fichier | URL source |
|---|---|
| `davenport-preventative-maintenance.html` | https://www.davenportmachine.com/blog/preventative-maintenance-and-troubleshooting-for-multi-spindle-screw-machines/ |
| `davenport-understanding-machine-heads.html` | https://www.davenportmachine.com/blog/understanding-machine-heads |
| `davenport-dinosaurs.html` | https://todaysmachiningworld.com/davenport-screw-machine-history/ |

### Références externes (non téléchargées)

- Tech tips Davenport (page index) : https://www.davenportmachine.com/resources/technical-tips-davenport-machines-parts/
- Bulletins produit : https://www.davenportmachine.com/engineering-bulletins/
- Rebuilds ISMS (inclut le 5080-34-1-SA) : https://www.internationalscrew.com/pages/Services/machine_partial_rebuilding.htm
- Pièces ISMS : https://www.internationalscrew.com/html/davenport_automatic_catalog.htm
- Hye-Tech (distributeur) : https://hyetech.com/thread-rolls-tooling/davenport-replacement-parts/
- SettersTools (galet/axe) : https://setterstools.com/item/195 et /item/197
- Machines d'occasion : graffpinkert.com, swistek.com (~10–37,5 k$)
- AM Maroc : dpsd.ma (scan→CAO→SLM), 3dware.ma, dssf.fr, Thales 3D Maroc (medias24.com, 06/11/2025)
- Coûts AM : astrela3d.eu/en/metal-3d-printing-cost/ (~€3,5–10/cm³ LPBF)
- Parts List Book scanné (23 Mo, à télécharger manuellement) : http://vintagemachinery.org/pubs/detail.aspx?id=33465
- Manual opérateur 1983 : https://industrialmanuals.com/davenport-model-spindle-screw-machine-operators-instruction-manual-p-1230.php (~93 $) ; https://store.lathes.co.uk/document/md76 (~52 £)
