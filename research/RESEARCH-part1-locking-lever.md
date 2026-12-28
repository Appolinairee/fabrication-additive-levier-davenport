# Deep research — Pièce 1 : Levier de verrouillage (Davenport Model B)

Date : 28/12/2026. Sources : web (davenportmachine.com, hyetech.com, internationalscrew.com, setterstools.com, vintagemachinery.org, practicalmachinist.com, todaysmachiningworld.com, brevets, GE Additive, littérature AM-spare parts).

## 1. Identification de la pièce

La pièce est très probablement le **Locating Lever 5080-34-1** (ou l'ensemble **5080-34-1-SA Locating Lever Assembly**), prolongé par le **Cam Lever – Locating 5080-35-1**. Le slide Howmet les nomme « Cam Lever – Locating » et donne ≈ 15 cm — cohérent avec notre modèle V3 (≈ 120 mm).

Références associées (extraites de la nomenclature officielle, turningconcepts.com + internationalscrew.com) :

| Repère | N° | Désignation |
|---|---|---|
| Levier principal | 5080-34-1 | LOCATING LEVER |
| Kit d'upgrade | 5080-34-1-SA | LOCATING LEVER ASSEMBLY KIT (roulements aiguilles) |
| Extension | 5080-35-1 | CAM LEVER - LOCATING |
| Vis d'extension | 5080-35-1-S | CAM LEVER SCREW |
| Embase/support | 5080-201 | CAM LEVER SUPPORT BRACKET |
| Goujon | 5080-215 | CAM LEVER BLOCK STUD |
| Vis bague | 5080-35-SB | CAM LEVER BUSHING SCREW |
| Vis six pans | 5080-35-SS | SOCKET SCREW 7/16-14 X 2-1/2 |
| Écrou/bague excentrique | 5080-196 / 5080-196-RM | LOCATING LEVER ECC BUSHING |
| Goupille de montage | 624-1 | LOCATING LEVER STUD (soft pin .250) |
| Arbre d'étude | 624-2-SA | Needle Bearing Locating Lever Stud Assembly (bulletin OEM 2018) |
| Galet | 5080-36 | LOCATING LEVER ROLL |
| Axe de galet | 5080-37 | LOCATING LEVER ROLL PIN |
| Came | 5080-75-1 | LOCATING & CLAMPING CAM (sur arbre 5080-69/75-1) |
| Butée/levier | 729 | LEVER BLOCK ; 724-1…724-5 | LOCATING BLOCKS (sur barillet) |
| Tête tournante | 8-SA / 8-SA-OS | REVOLVING HEAD (Ø ~8,79 po) |
| Tête fixe | 9-27 | STATIONARY HEAD |

Pièce 2 (« support de barillet », ≈ 30 cm) = **MB-380-2 / 5080-380-7 REV HEAD SUPPORT RING** (anneau de support de la tête tournante).

## 2. Fonction réelle (documentée par le constructeur)

- Verrouille et localise la **tête tournante (barillet)** après chaque indexation (mouvement de Geneva, index ≈ 0,4 s).
- La tête doit arriver **à ±0,001 po (~±0,025 mm)** sur les 5 blocs de localisation (724-1…5) — contrôle décrit dans le tech tip « Check locating blocks ».
- Le levier doit **dégager les blocs pendant l'index**, puis venir en contact **côté angle d'abord**, avec un « pushback » de **0,012 po (~0,3 mm)** à la fermeture.
- Réglage : la bague excentrique 5080-196 positionne le levier pour que la broche 3 soit < +0,002 po. La came 5080-75-1 reproduit le cycle.
- Maintenance : vérifier mensuellement que le levier verrouille correctement et que le galet tourne ; soupçon de torsion de l'arbre de cames avant (5080-69).

### Procédure d'installation officielle (TT-5080-34-1, OCR du PDF scanné)

1. Mesurer l'ouverture de montage au planer gauge → cote d'interface critique.
2. Bague excentrique 5080-196 insérée par la gauche ; cotes reportées (écart à reprendre par rognage).
3. Porter au bleu les deux faces, monter avec la goupille 624-1 ; rectifier par rodage jusqu'à **90 % de portée** (surface lisse, sinon « pick-up »).
4. Cale (wedge) pour simuler le fonctionnement ; indicateur sur broches 3 et 5 ; régler l'excentrique (< +0,002").
5. Perçages : trous de goupille Ø .248" (~Ø6,3 mm) sur ~1/2" de profondeur, soft pin Ø .250" ; vis **1/4-20 × 1/2** (réf. 834-10-8) ; alésage/rageage **7/16-14** pour la vis de bague ; taraudage **3/8-16** traversant pour l'excentrique.

→ Ces éléments confirment et précisent l'analyse fonctionnelle du rapport : perçages, taraudage (ce n'est **pas** un taraudage dans la lumière mais des fixations), face plane d'appui, came et galet.

## 3. Contexte machine et donneur d'ordre

- **Davenport Model B** : tour automatique multibroche 5 broches, breveté 1902, construit à Rochester NY, **toujours fabriqué aujourd'hui** par Brinkman Products (Davenport Machine). ~3 000 lb, moteur 10 hp, index 75/60/45, moteurs 500–4500 tr/min broches, entraînement par cames (9 cames). Brevets : US 7 930 956 (tool arm), EP 1960687, US 11 351 647 (indexation Geneva + capteur).
- Encore en service dans le monde (forums : Nashville, Shanghai, Bangalore ; atelier Howmet Casablanca).
- **Howmet Aerospace Maroc** (Midparc, Nouaceur, Casablanca) : site fixation aéronautique AS9100/EN9100, a présenté ce projet à l'École Centrale Casablanca (slides extraits : pièce 1 « Cam Lever – Locating », 15 cm ; pièce 2 « Revolving Head Support Ring », 30 cm).
- **Attention argument** : la pièce n'est **pas obsolète** — OEM vend le kit 5080-34-1-SA avec roulements à aiguilles (retrofit tous modèles, depuis 2018). L'argument AM doit donc porter sur **délai, coût rendu, logistique Maroc**, pas sur l'indisponibilité. Davenport stocke ~4 000 références et expédie dans le monde, mais depuis les USA.
- Concurrents/après-vente : ISMS (internationalscrew.com, Milford CT — rebuilds & parts), Hye-Tech (distributeur autorisé), SettersTools (galets/axes seuls). Prix sur demande — à collecter pour le comparatif éco.
- Rebuilds : ISMS propose un « upper end rebuild » incluant le 5080-34-1-SA — la pièce est une référence de maintenance courante.

## 4. Documents exploitables pour le rapport

- Manual opérateur Model B 1983 (158 p., en vente ~80–93 $ ; aussi via lathes.co.uk ~52 £) — vues éclatées, cotes.
- **Parts List Book Model B** (vintagemachinery.org, scan 23 Mo ; aussi Amazon/Bound) — page 5 = le levier ; cotes et nomenclature.
- Tech tips Davenport (gratuites) : installation du levier, contrôle des blocs, bulletin 624-2-SA.
- Machine Condition Checklist (item 4 : head locking & locating arm).
- Notre CAO V3 + LISEZ-MOI : déjà honnête sur les estimations.

## 5. Comment ça aide le projet

1. **Analyse fonctionnelle** : on connaît maintenant la fonction exacte (verrouillage/indexation), les organes en contact (cames, galets, blocs, excentrique) et les cotes de réglage (±0,001", +0,002", 0,012"). La « lumière carrée » du modèle est probablement la fenêtre d'accès/du galet ou de l'extension 5080-35-1 → à confirmer sur machine.
2. **Rétro-conception** : les interfaces sont identifiées → le tableau C1–C15 peut être pré-rempli (entraxe levier/bloc, Ø goupille .250", perçage .248", pas 1/4-20 et 7/16-14, 3/8-16). Reste le relevé physique.
3. **Variantes** : la bague excentrique et la portée 90 % suggèrent une variante B qui **intègre ou fiabilise le réglage** ; l'upgrade OEM roulements à aiguilles (624-2-SA) est un précédent officiel de modernisation → la variante AM peut être positionnée comme « équivalent/performance ≥ OEM ».
4. **Étude éco** : comparer prix OEM (à demander), ISMS/Hye-Tech, refabrication locale AM, et coût d'arrêt machine (index ~0,4 s, production série → chaque heure d'arrêt coûte cher).
5. **DFAM** : la forme actuelle (fonderie + usinage partiel) a des bossages et rayons dictés par la coulée ; l'AM permet de l'alléger et d'intégrer des transitions douces là où le levier subit les efforts de verrouillage cycliques.

## 6. Points de vigilance

- Ne pas affirmer « pièce introuvable » : elle est au catalogue OEM. Formuler : « délai d'approvisionnement long, coût unitaire élevé, dépendance logistique ».
- Le levier travaille **à chaque index** (~8 640 cycles/h à 0,4 s) → dimensionnement fatigue/vibrations, coefficient de sécurité à justifier en simulation.
- Trous taraudés : en AM, tarauder après impression (perçage + taraudage) ou concevoir des inserts ; ne pas imprimer les filets.
- Les cotes du modèle V3 restent hypothétiques tant que le relevé C1–C15 n'est pas fait.

## 7. Approfondissement (2e passe)

### 7.1 Contexte économique machine

- Davenport Model B d'occasion : **~10 000 $** (1971, partiel, Graff-Pinkert) à **~37 500 $** (1996 reconditionné, Swistek). Un crash de tête tournante (côtes fissurées, démontage complet) = coût et arrêt majeurs → le verrouillage est critique.
- Bulletin **5134-1 Geneva Motion Star Wheel** : l'usure du coussinet bronze de la roue de Geneva provoque une indexation irrégulière, **cause principale de crashs de tête tournante** ; les roulements à aiguilles durent ~10× plus longtemps. Chez le levier de localisation, même problème : coussinets bronze → réglages répétés, « pick-up »/grippage, variation d'index.
- Maintenance officielle (blog Davenport) : contrôle mensuel — « le levier de localisation doit verrouiller correctement et le galet doit tourner » ; soupçon de torsion de l'arbre de cames avant ; contact **côté angle d'abord avec 0,012" de rappel**.

### 7.2 Écosystème AM au Maroc (faisabilité locale)

- **DPSD Engineering** (Aïn Sebaa, Casablanca) : fait exactement ce cas d'usage — scan de pièce usée/obsolète → modèle CAO → impression SLM (métal), SLA/FDM (polymères), petites séries. Contact direct possible.
- **3dware.ma** (Témara) : service SLM/DMLS, acier inox, titane, aluminium, aciers à outils, Inconel ; post-traitements CNC/thermique.
- **DSSF** (Tanger/Kénitra/Casablanca/Agadir) : FA métal + reprise d'usinage des portées fonctionnelles.
- **Thales 3D Maroc** (Casablanca) : > 50 000 pièces aéronautiques/spatiales produites depuis 2017 — preuve d'écosystème industriel local.
- Comment exploiter : la pièce est à Casablanca (Howmet Midparc) → refaire et imprimer **localement** élimine le délai transatlantique ; argument central de l'étude éco.

### 7.3 Ordres de grandeur coût AM (données marché)

- LPBF acier inoxydable : ~**€3,5–10 / cm³** ; pièce seule ~€155–625 ; ×1,5–2 pour une pièce unique vs lot de 10.
- Notre pièce : ~**67 cm³** (verification.json) → ordre de grandeur **~500–900 €** brut imprimé, hors reprise d'usinage et sans chiffrage Casablanca — à comparer au prix OEM (sur demande) + fret + délai.
- ABL/BAE : 17-4PH ~1 100–1 300 MPa (H900) vs 316L ~550–650 MPa — le 17-4PH est le candidat pour une pièce de verrouillage chargée ; source originale à identifier (fonte GS ou acier moulé ?).

### 7.4 Fichiers téléchargés dans `research/sources/`

- `davenport/` : 11 tech tips (installation levier, contrôle blocs, embrayages, crosses slides, slotter, rodage broches…), machine condition checklist, bulletin 624-2-SA (levier roulements à aiguilles), bulletin 5134-1 (roue Geneva), World of Attachments.
- `parts-catalogs/` : nomenclature complèteTurning Concepts (120 p.) + catalogue ISMS (HTML).
- `am-economics/` : 3 white papers GE Additive (fuel nozzle LEAP : −95 % stock, −30 % coût, ×5 durée ; exemples délai).
- `forums/` : pages Davenport maintenance/têtes + article « Davenport Dinosaurs ».
- **Non récupéré** : Parts List Book Model B scanné (23 Mo) sur vintagemachinery.org — site injoignable au moment du téléchargement ; à prendre manuellement (page 5 = le levier). Manual opérateur 1983 : ~80–93 $ (industrialmanuals.com) ou ~52 £ (lathes.co.uk).

### 7.5 Sources complémentaires à solliciter (actions manuelles)

- Demander le plan cotation 5080-34-1 / page 5 du Parts List Book auprès de Davenport (portail client), Hye-Tech ou ISMS.
- Prix : devis ISMS, Hye-Tech, SettersTools (galet/axe seuls), distributeur EU de Davenport.
- Sur site : relever la pièce réelle + noter le jeu, l'usure de l'œillet, la matière (test aimant/étincelle/dureté).
