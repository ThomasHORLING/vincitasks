# Rapport de TP – CI/CD M1

Nom(s) : Thomas HÖRLING
Dépôt : https://github.com/ThomasHORLING/vincitasks

## Jour 1 – Contrôle des changements et premier pipeline
- Règles de protection choisies et justification : 
    - Require a pull request before merging : Permet d'empêcher l'intégration directe d'une version sans révision préalable ou sans avoir été correctement testée
        - Require approvals : Oblige à faire réviser une Pull Request par un autre collaborateur (1 approbation par défaut), empêchant ainsi la fusion d'une Pull Request sans validation
        - Dismiss stale pull request approvals when new commits are pushed : Permet de forcer les collaborateurs à revoir les nouveaux commits avant de pouvoir fusionner la Pull Request
    - Require conversation resolution before merging : Permet d'empêcher la fusion d'une Pull Request tant que les conversations n'ont pas été résolues (par exemple, lorsqu'une discussion est engagée au sujet d'un aspect du nouveau code qui semble étrange ou problématique).
    - Disallow force pushes : Empêche les force pushes sur la branche protégée, la protégeant ainsi contre les modifications forcées susceptibles d'entraîner des problèmes.
    - Disallow deletions : Empêche la suppression des branches protégées, notamment lorsque d'autres push pourraient encore être effectués ou que certaines fusions n'ont pas encore été réalisées.
- Preuve du refus de push direct (capture) :

![alt text](image.png)
- Durée du pipeline avant / après cache :
Sans cache:
8 seconde lint
11 seconde 3.11
13 secondes 3.12

1ère fois avec cache:
8 seconde lint
11 secondes 3.11
12 secondes 3.12

2ème fois avec cache:
6 seconde lint
10 seconde 3.11
12 seconde 3.12

6 secondes se sont écoulées entre le déclenchement du pipeline et l'apparition de l'erreur. Cette valeur est importante, car plus ce délai est court, plus la détection de l'erreur est rapide, ce qui permet également de la résoudre plus rapidement.

- Difficultés rencontrées :

Pour la partie A, plusieurs difficultés liées au développement ont été rencontrées, notamment lors de l'ajout de la fonctionnalité priority dans le code, ainsi que dans la compréhension et l'intégration du code correspondant.

Pour la partie B, plusieurs difficultés liées au copier-coller du pipeline ont été rencontrées (problèmes d'indentation), ainsi que des problèmes liés à l'ajout du code mentionné précédemment (virgules manquantes, parenthèses mal placées, etc.), entraînant des erreurs lors de l'exécution. (Voir les captures d'écrans d'erreurs dans preuves/TP1/B/)

Pour la partie C, beaucoup de difficultées au niveau de la syntaxe et au niveau de l'indentation du fichier yaml du ci.yml, causant de nombreux erreurs de pipeline (Voir la capture d'ecran dans preuves/TP1/C/)

## Jour 2 – Build, versionnement et déploiement continu

vincitasks:local 1.62GB 416MB avec python 3.12
vincitasks:local 196MB 47.3MB avec python 3.12-slim

L'image slim est beaucoup plus petite car c'est une version qui a été allégé, ainsi permettant de reduire ca taille, ainsi que son espace d'attaque

## Jour 3 – Sécurité dans le pipeline (secrets, SAST, SCA)

## Jour 4 – DAST, non-régression, performance du pipeline
