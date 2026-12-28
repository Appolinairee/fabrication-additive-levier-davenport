# PLAN — Projet Fabrication Additive : levier de verrouillage Davenport Model B

**Objectif** : démontrer (ou infirmer) la pertinence technique et économique de la fabrication additive pour la pièce de rechange n°1 (locating lever ~5080-34-1, ≈15 cm) du Davenport Model B de Howmet Aerospace Casablanca.

**Contraintes réelles** : la pièce physique est disponible au **fablab** (pas de machine, pas de dossiers Howmet). Toutes les infos fonctionnelles viennent du local : `research/RESEARCH-part1-locking-lever.md`, photos `part-1/`, sources OEM `research/sources/`.

## Avancement

- [x] Recherche documentaire + identification de la pièce
- [x] Modèle CAO V3 photographique (estimations visuelles)
- [ ] Relevé au fablab + A0 + variantes + simulation + étude éco

## Étape 1 — Analyse fonctionnelle (technique uniquement)

Finaliser la section 1 du rapport — **rien d'économique ici** :

- Confirmer/corriger les fonctions FP/FC et les critères à partir des specs OEM trouvées (±0,001", rappel 0,012", filets, Ø goupille)
- Compléter le tableau 1.5 (critères techniques chiffrables : cotes, ajustements, tenue)
- Ajouter le diagramme des interacteurs (pieuvre) à partir de la nomenclature
- Documenter les hypothèses restantes (matière, composant de la lumière, repère exact)
- FC7 (coût/délai) reste un critère de contrainte dans le tableau, **sans chiffrage** — l'étude éco est en étape 5

**Livrable** : section 1 terminée.

## Étape 2 — Rétro-conception

- **Relevé au fablab** : C1–C15 au pied à coulisse, masse à la balance, matière (aimant/étincelle/dureté), photos cotees, état d'usure
- **Modèle A0** : reconstruire la pièce depuis les mesures dans `cad-model/build.py` (rendre les cotes paramétrables via `parameters.json`)
- Validation : masse CAO vs réelle (< 5 %)

**Livrable** : A0 figé (STEP/STL) = référence.

## Étape 3 — Conception des variantes

- **A (réplique)** : A0 + surépaisseurs d'usinage sur les zones fonctionnelles
- **B (DfAM)** : mêmes interfaces, formes libérées (ogive lumière, transitions, évidement)
- Chaque modif justifiée par un gain chiffré

**Livrable** : A et B (STEP/STL) + source paramétrique.

## Étape 4 — Vérification

- Simulation A0/A/B sous le même cas de charge (effort de verrouillage à estimer)
- Comparer déplacement/contrainte ; vérifier le débattement dans la lumière
- Compléter le tableau comparatif 3.7 (volume, masse, supports, temps, simulation)

**Livrable** : tableau comparatif rempli.

## Étape 5 — Étude économique + conclusion

- Devis : OEM (ISMS/Hye-Tech), AM local (DPSD, 3dware, DSSF), revient
- Coût/délai A vs B vs achat OEM ; matrice de décision
- Conclusion : la FA est-elle pertinente pour ce volume de rechange ?

**Livrable** : section éco + conclusion + rapport final.

## Hypothèses de travail (à corriger au relevé)

1. Repère : 5080-34-1 (levier principal), pas l'extension 5080-35-1
2. Matière : fonte ou acier — test au fablab
3. Lumière carrée : espace d'accès/galet — à confirmer sur la pièce
4. Effort de verrouillage : à estimer (index 0,4 s → ~8 600 cycles/h)
