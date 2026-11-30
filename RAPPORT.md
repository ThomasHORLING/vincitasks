# Rapport de TP – CI/CD M1

Nom(s) : Thomas HÖRLING
Dépôt : https://github.com/ThomasHORLING/vincitasks

## Jour 1 – Contrôle des changements et premier pipeline
- Règles de protection choisies et justification : 
    - Require a pull request before merging : Permet d'empecher un push d'une version sans revision, ou qui n'a pas été tester correctement
        - Require approvals : Oblige la revue d'une Pull Request par un autre collaborateur (par défaut sur 1) empechant la merge de pull request sans revue
        - Dismiss stale pull request approvals when new commits are pushed : Permet de forcer les collaborateurs de revoir des nouveaux petit commits pour pouvoir les merges
    - Require conversation resolution before merging : Permet d'empecher la fusion de la PR sans avoir résolu de conversation (exemple si une discussion a commencé sur un aspect du nouveau code qui semple bizarre ou problématique)
    - Disallow force pushes : Empêche le forcage de push sur la branche protégée, la protégeant de problème de mauvais code, etc.
    - Disallow deletions : Empêche la deletion de branches, sur lequel d'autres push pourrait se passer ou des merges n'ont pas été encore réalisée
- Preuve du refus de push direct (capture) :

![alt text](image.png)
- Durée du pipeline avant / après cache :
Avant:
    - 11 secondes totale
    - 6 secondes pour l'étapes pip install
Après:

- Difficultés rencontrées :

## Jour 2 – Build, versionnement et déploiement continu

## Jour 3 – Sécurité dans le pipeline (secrets, SAST, SCA)

## Jour 4 – DAST, non-régression, performance du pipeline
