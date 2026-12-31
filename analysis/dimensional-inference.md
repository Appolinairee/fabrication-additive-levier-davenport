# Inférence dimensionnelle — cam lever (5080-35-1 probable, ex-5080-34-1)

> **⚠ Révision** : la pièce est probablement le **5080-35-1**. Les cotes OEM du tableau (goupille 624-1, excentrique, bearing 90 %, filets) proviennent de **TT-5080-34-1** — elles décrivent le levier principal, pas nécessairement notre pièce. Elles restent des **bornes plausibles** (même famille, même machine) mais leur attribution est suspendue. Les filets du cam lever (socket screw 7/16-14, cam lever screw, bushing screw — nomenclature PLB p.74) sont les candidats prioritaires à relever.

Statut : **inférence documentaire**, pas mesure. Chaque valeur est assortie d'une confiance et d'un moyen de vérification. Le relevé fablab (`releve-checklist.md`) confirme ou corrige.

## 1. Cotes réelles ancrées (sources OEM)

| Repère | Cote | Source |
|---|---|---|
| Goupille 624-1 / trou « D » | percé **Ø .248"** (6,30 mm), pin **Ø .250"** (6,35 mm), profondeur ~**3/4"** (19 mm) | TT-5080-34-1 §12 |
| Taraudage ¼-24 × ½" (réf. 834-10-8) | taraud ~Ø5,1 mm, **pas 1,058 mm** | TT §12 |
| Taraudage 7/16-14 (vis de bague) | taraud ~Ø10 mm, **pas 1,814 mm** | TT §13 |
| Perçage excentrique | 5/16" → taraudage **3/8-16** : taraud ~Ø8,5 mm, **pas 1,588 mm** | TT §14 |
| Réglage excentrique | broche 3 < **+0,002"** (±0,05 mm) ; excentrique rectifié **+.002"** ; bearing **90 %** | TT §4, §6, §10 |

## 2. Mesures pixel (codex, 6 photos — approximatives ±10-15 %)

Image la plus frontale (`12.51.13 (1)`, bbox 1196×526 px) :

| Feature | Ø pixels | Type présumé |
|---|---|---|
| Trou A | 84 | alésage traversant |
| Trou B | 178 | alésage traversant |
| Trou C | 111 | taraudage dans la fenêtre |

Autres images : rapport à `photo-observations.md` et mesures brutes archivées (`research/photo-measurements-pixels.md`).

## 3. Hypothèses de calibration (image frontale)

| Hypothèse | Ancre | Échelle | Enveloppe estimée | Alesages | Taraudage |
|---|---|---|---|---|---|
| **A** | petit alésage = 8 mm | 10,5 px/mm | **~114 × 50 mm** | 8,0 et 17,0 mm | 10,6 mm |
| **B** | alésage A = pivot Ø6,35 mm | 13,2 px/mm | **~90 × 40 mm** | 6,3 et 13,5 mm | 8,4 mm |

Arguments :
- **B** : le taraudage de 8,4 mm ≈ taraud 3/8-16 (8,5 mm) — très cohérent ; l'enveloppe 90×40 est plus petite que notre convention 120×50.
- **A** : l'enveloppe 114×50 rejoint notre modèle ; le taraudage 10,6 mm ≈ 7/16-14 (11,1 mm).
- Les deux sont auto-cohérentes : **seule la mesure réelle du pivot et de l'enveloppe arbitre**.

## 4. Conséquences pour `parameters.json`

- **Pas de filet** : nos valeurs 1,4/0,8 mm sont fausses. Candidats OEM : 1/4-24 → **1,058**, 7/16-14 → **1,814**, 3/8-16 → **1,588** mm. **Attention** : ces trois filets sont taraudés dans le levier principal 5080-34-1 — si notre pièce = 5080-35-1, les trous correspondants sont des **traversants** (Ø = passage vis, pas taraudage).
- **Alésages** : le pivot (goupille .250") doit être ~Ø6,4 mm — ni 16 ni 8 mm dans le modèle actuel. Le « grand alésage » Ø16 pourrait être le siège de la bague excentrique 5080-196 ; le « petit » Ø8 le pivot ou un passage de vis.
- **Enveloppe** : 90×40 (B) ou 114×50 (A) contre 120×50 actuel → la pièce est peut-être surestimée de 5-25 %.

## 5. Protocole de vérification au relevé (par ordre de pouvoir discriminant)

1. **Longueur hors tout** → tranche A vs B immédiatement.
2. **Ø alésage du pivot** (repérer la broche 624-1) → ~6,4 mm confirme B.
3. **Ø des deux alésages** et **Ø des taraudages** → identification ¼-24 / 7/16-14 / 3/8-16 par jauge à filets.
4. **Échelle photogrammétrique** : une photo avec règle graduée dans le cadre → recalage fin de toutes les cotes.

## 6. Limites

- Mesures pixel sur photos inclinées : les Ø apparents sous-estiment les vrais Ø ; les rapports entre features de la même image restent exploitables.
- Aucune correspondance feature↔repère OEM n'est prouvée : c'est l'objet du relevé.
