# Traçabilité — Cam Lever « Locating »

> **⚠ Révision d'identification** : pièce probablement = **5080-35-1** (extension). La matrice ci-dessous reflète l'hypothèse « levier principal » — les lignes FS1–FS9 seront remappées sur les fonctions FS1'–FS6' (`FUNCTIONAL-ANALYSIS.md` §3a) après confirmation du repère gravé.

Matrice maîtresse : chaque fonction est reliée à ses contraintes (K#), ses risques, son mode de vérification et la mesure de relevé qui la lève. C'est l'outil de consolidation M6 et la checklist de validation des variantes.

## Fonctions principales

| FS | FT clés | Contraintes | Risques | Vérification | Relevé |
|---|---|---|---|---|---|
| FS1 Verrouiller/localiser | FT1.1–1.5 | K1, K2, K10, K14 | Usure contact (critique), impact engagement | Contrôle blocs ±0,001", rappel 0,012" | Faces contact, bras de levier, effort |
| FS2 Dégager | FT2.1–2.3 | K10, K17 | Grippage | Observation course complète | Course levier, lumière |
| FS3 Transmettre came→levier | FT3.1–3.3 | K17 | Usure galet/axe, torsion arbre | État galet/axe, lubrification | Alésage galet, Ø axe |
| FS4 Reporter effort | FT4.1–4.3 | K9, K14, K16 | Fatigue bras, concentration contrainte | Calcul σ, portée 90 % | Bras pivot→contact, épaisseurs, rayons |
| FS5 Réglage | FT5.1–5.3 | K3, K6, K18 | Déréglage | Réglage broche 3 < +0,002" | Taraudage 3/8-16, excentrique |
| FS6 Vibrations | FT6.1–6.2 | K15 | Jeu pivot, résonance | Jeu mesuré, observation | Ø alésage (2 directions), goupille |
| FS7 Environnement | FT7.1–7.2 | K13 | Corrosion, grippage, copeaux | Test matière, état surfaces | Matière, rayures, rétentions |
| FS8 Interchangeabilité | FT8.1 | K11, K16 | — | Cotes A0 = pièce réelle | Toutes les cotes |
| FS9 Montage | FT9.1–9.2 | K4–K9 | Desserrage goupille | Montage réel sans retouche | Perçages, filets, portée |

## Contraintes → mesure de relevé

| Contrainte | Mesure requise | Instrument |
|---|---|---|
| K1 ±0,001" | Répartition des 5 blocs (sur machine si possible) | Comparateur |
| K2 rappel 0,012" | Course de fermeture | Pied à coulisse/jauge |
| K3 +0,002" | Réglage excentrique | Comparateur |
| K4/K5 Ø .248/.250" | Ø alésage + jeu goupille | Alésomètre/pied à coulisse ×2 directions |
| K6–K8 filets | Identification + état des 3 filets | Jauge à filets/vis étalon |
| K9 portée 90 % | Contrôle au bleu au montage | Bleu + essai |
| K10 dégagement | Course du levier | Observation/mesure |
| K14 effort | Estimation : moment bras × effort came | Dynamomètre si possible |
| K15 cadence | Confirmé : ~0,4 s/index | Spec machine |
| K16 encombrement | L × l × h max | Pied à coulisse |

## Risques → parade dans les variantes

| Risque | Parade A (réplique) | Parade B (DfAM) |
|---|---|---|
| Usure contact (critique) | Restaurer faces, matière ≥ origine | Matériau LPBF supérieur + géométrie contact optimisée |
| Ovalisation pivot | Alésage repris à cote nominale | Idem + ajustement maîtrisé |
| Fatigue bras | Garder section/matière | Rayons de transition optimisés, chemin de charge direct |
| Impact engagement | Idem | Éventuellement amortissement de course |
| Grippage | Faces propres | Suppression rétentions huile/copeaux |
| Corrosion | Matière inox/acier | 17-4PH ou 316L |
