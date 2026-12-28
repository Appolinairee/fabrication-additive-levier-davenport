# Prototype visuel du levier Davenport

Accord utilisateur : reconstruction visuelle, aperçu tournant, correction puis export imprimable et source modifiable.

## Direction retenue

CAO paramétrique CadQuery : contour asymétrique observé, face arrière plane, épaisseurs variables sur l'autre face, ouverture rectangulaire arrondie, grand alésage, œillet et trous latéraux. Aucune optimisation DfAM à ce stade. Pas de reproduction des dégâts de l'œillet ni de faux filetage : les taraudages sont représentés par des passages cylindriques.

Toutes les valeurs sont des hypothèses visuelles en millimètres. La longueur hors tout de 120 mm est une convention de travail, pas une mesure. Le modèle n'est pas A0 validé du rapport. Les photos ne justifient aucune tolérance ni compatibilité mécanique.

## Exécution

- [x] Examiner les photos de face, de dos et de chant et lire le rapport.
- [x] Construire un solide unique avec contours arrondis et reliefs progressifs.
- [x] Exporter STEP et STL depuis ce même solide ; fournir source Python et paramètres JSON.
- [x] Vérifier validité CAO, maillage fermé, un seul composant et cohérence des exports.
- [x] Produire un aperçu tournant à partir du maillage exporté et vérifier son fonctionnement.

Référence API : https://cadquery.readthedocs.io/en/latest/importexport.html
