# Estimation de l'effort — cam lever Davenport

> **⚠ Révision** : si la pièce = 5080-35-1, l'effort à dimensionner est celui **transmis par la came via le galet** (point d'application = interface galet/axe 5080-36/37, puis report sur le levier principal 5080-34-1) — pas l'effort de verrouillage des blocs, qui s'applique au levier principal. La méthode reste identique, seul le point d'application et le bras de levier changent.

K14 : effort inconnu, à estimer. Méthode : remonter la chaîne d'effort depuis la came jusqu'au contact sur les blocs.

## 1. Ce qu'on sait

- Indexation : **0,4 s constant** pour « indexing head, feeding stock » (catalogue World-of-Attachments ; 0,3 s sur le nouveau servo) — le cycle complet d'usinage est plus long et non documenté ; débit exemple : 75 pièces/min (laiton, 8 filets)
- Le verrouillage doit tenir le barillet pendant l'usinage : la came de localisation et serrage (5080-75-1) agit via galet/axe (5080-36/37)
- Effort de serrage de la came : inconnu, mais la même came gère probablement le serrage du chucking (barrel chuck)
- Machine : 10 hp, broches 500–4 500 tr/min

## 2. Ordres de grandeur à calculer au relevé

| Grandeur | Comment l'obtenir | Sert à |
|---|---|---|
| Bras de levier (pivot → contact bloc) | Mesure relevé | Moment = F × bras |
| Bras de levier (pivot → contact galet) | Mesure relevé | Conversion effort came → effort bloc |
| Course angulaire du levier | Mesure/géométrie | Cinématique |
| Effort came | Estimation par analogie (couple index / course came) ou mesure dynamomètre | F_came |
| Effort bloc estimé | F_bloc ≈ F_came × (bras_galet / bras_bloc) × rendement | Dimensionnement variante |

## 3. Hypothèses de calcul à documenter

- **Pression du galet réglable** (« Set roll pressure », TT-5080-34-1) → l'effort de verrouillage est **ajustable sur machine** : le dimensionnement porte sur la capacité (effort max réglable), pas sur une valeur unique
- Effort came : à borner entre 0,5 et 5 kN (ordre de grandeur typique — à valider)
- Rendement contact galet/came : ~0,9 (roulement)
- Effort de verrouillage résultant : probablement **0,5–5 kN** au contact blocs — à confirmer
- Le rappel 0,012" et le ±0,001" impliquent un effort **constant et suffisant** : le dimensionnement se fait sur le maintien en charge, pas sur la rupture

## 4. Cas de charge pour la simulation (étape 4)

- **LC1 — verrouillage** : effort bloc estimé, appliqué sur la face de contact, direction normale aux blocs
- **LC2 — déverrouillage** : effort inverse (ressort de rappel éventuel ? à identifier sur la pièce)
- **LC3 — vibration** : chargement dynamique au premier mode propre du bras (si temps)

## 5. Points à vérifier sur la pièce réelle

- Présence d'un ressort/retour (le levier revient-il seul ?)
- Contact came : galet ou surface directe ?
- Course réelle du levier (amplitude angulaire)
