# Rapport de TP – CI/CD M1

Nom(s) : Thomas HÖRLING
[Dépôt : https://github.com/ThomasHORLING/vincitasks](https://github.com/ThomasHORLING/vincitasks)

## Jour 1 – Contrôle des changements et premier pipeline

## 1. TP 1A – Dépôt et règles de contribution

### 1.1. Mise en place du dépôt GitHub

Dans un premier temps, on teste le lancement de l'application avec les commandes qui ont été donné dans les consignes:

![](/vincitasks/preuves/TP1/A/preuve_tp1_check_1.png)

Puis, un dépôt GitHub public nommé `vincitasks` a été créé afin d'accueillir le code source de l'application VinciTasks.

Le dépôt a ensuite été initialisé localement avec Git, puis synchronisé avec GitHub sur la branche principale `main`.

Cette première étape permet de centraliser le code source et de disposer d'un historique des modifications. Elle constitue également le point de départ de la mise en place d'un processus de développement collaboratif et sécurisé.

Puis des fichiers CODEOWNERS et pr_pull_template.md sont créé dans le fichier .github, pour but d'assigner des propriétaires a certaines partie du code ainsi que d'avoir un template de commentaire de Pull Request


[Voir template](/vincitasks/.github/pull_request_template.md)
[Voir fichier codeowners](/vincitasks/.github/CODEOWNERS)

![](/vincitasks/preuves/TP1/A/preuve_tp1_pull_template.png)
![](/vincitasks/preuves/TP1/A/preuve_tp1_codeowners.png)

### 1.2. Protection de la branche principale

Afin de sécuriser la branche `main` et d'éviter l'intégration de modifications non vérifiées, plusieurs règles de protection ont été activées sur GitHub.

Les règles retenues sont les suivantes :

![](/vincitasks/preuves/TP1/A/preuve_tp1_protection_branche.png)

- **Require a pull request before merging :** impose le passage par une Pull Request avant toute intégration dans la branche principale. Cela permet d'éviter les modifications directes et de mettre en place une étape de vérification du code avant sa fusion.

- **Require approvals :** impose une validation préalable de la Pull Request par un autre collaborateur. Une approbation permet de s'assurer que les modifications ont été examinées avant leur intégration.

- **Dismiss stale pull request approvals when new commits are pushed :** invalide les approbations précédentes lorsqu'un nouveau commit est ajouté à une Pull Request. Cela garantit que les nouvelles modifications sont également examinées par les relecteurs.

- **Require conversation resolution before merging :** empêche la fusion d'une Pull Request tant que les discussions et commentaires de revue n'ont pas été résolus. Cette règle permet de s'assurer que les remarques importantes ont été prises en compte.

- **Disallow force pushes :** interdit les push forcés sur la branche protégée. Cela évite l'écrasement de l'historique Git et la suppression involontaire de commits existants.

- **Disallow deletions :** interdit la suppression de la branche protégée `main`, afin de préserver la branche principale et son historique.

Ces règles permettent de mettre en place un processus de contribution plus fiable, dans lequel chaque modification doit être examinée avant d'être intégrée.


### 1.3. Vérification du refus de push direct

Afin de vérifier le bon fonctionnement des règles de protection, une tentative de push direct sur la branche `main` a été effectuée.

Comme attendu, GitHub a refusé cette opération en raison des règles de protection configurées sur la branche.

**Preuve : refus d'un push direct sur la branche main**

![Preuve du refus de push direct](/vincitasks/preuves/TP1/A/preuve_tp1_blocage_push.png)

Cette vérification confirme que les modifications ne peuvent plus être intégrées directement dans la branche principale et qu'une Pull Request est désormais nécessaire.

### 1.4. Ajout de la fonctionnalité de priorité

[Voir le fichier db.py](/vincitasks/app/db.py)
[Voir le fichier routes.py](/vincitasks/app/routes.py)

Une nouvelle fonctionnalité a été ajoutée à l'application VinciTasks : la gestion du niveau de priorité des tâches.

Trois niveaux de priorité sont prévus :

- **Basse**
- **Normale**
- **Haute**

La priorité normale est définie comme valeur par défaut lorsqu'aucune priorité particulière n'est renseignée.

Cette évolution nécessite des modifications au niveau de la base de données et de la gestion des routes de l'application, afin de permettre l'enregistrement, la lecture et la validation de la priorité.

![](/vincitasks/preuves/TP1/A/preuve_tp1_ajout_chemin_priority_1.png)
![](/vincitasks/preuves/TP1/A/preuve_tp1_ajout_chemin_priority_2.png)
![](/vincitasks/preuves/TP1/A/preuve_tp1_ajout_priority_db.png)

Des tests doivent également permettre de vérifier le comportement attendu, notamment l'attribution de la priorité par défaut et le rejet d'une valeur invalide.
[Voir le fichier test_tasks.py](/vincitasks/tests/test_tasks.py)

![](/vincitasks/preuves/TP1/A/preuve_tp1_test_priority.png)

### 1.5. Difficultés rencontrées

Plusieurs difficultés ont été rencontrées au cours de cette première partie.

La principale difficulté concernait l'ajout de la fonctionnalité de priorité. La compréhension de l'architecture existante et l'identification des différentes parties du code à modifier ont demandé un certain temps d'adaptation.

Il a notamment fallu comprendre comment les données étaient enregistrées dans la base de données, récupérées par les routes et retournées dans les réponses de l'API.

Cette étape a permis de mieux comprendre l'organisation du projet et les interactions entre ses différentes composantes.

---

## 2. TP 1B – Mise en place du premier pipeline d'intégration continue

### 2.1. Création du workflow CI

Un premier workflow GitHub Actions a été mis en place dans le fichier :

`.github/workflows/ci.yml`

[Voir ci.yml](/vincitasks/.github/workflows/ci.yml)

L'objectif de ce workflow est d'automatiser les premières vérifications du projet à chaque push sur `main` et lors de l'ouverture ou de la mise à jour d'une Pull Request ciblant cette branche.

Le pipeline comprend notamment les opérations suivantes :

- Récupération du code source avec `actions/checkout`.
- Installation de Python 3.12 avec `actions/setup-python`.
- Installation des dépendances du projet.
- Vérification de la qualité du code avec Ruff.
- Exécution des tests automatisés avec Pytest.
- Génération d'un rapport de tests au format JUnit.

L'automatisation de ces opérations permet de détecter les erreurs avant que les modifications soient intégrées dans la branche principale.

![](/vincitasks/preuves/TP1/B/preuve_TP1_Etapes_pipeline.png)
![](/vincitasks/preuves/TP1/B/preuve_TP1_Etapes_pipeline_2.png)


### 2.2 Test Fail

Après la construction et le bon fonctionnement de la pipeline ci.yml, un test de non fontionnement de la pipeline a été réalisée.
Celui ci a été fait en changeant la parti "ok" du fichier routes.py dans la fonction health avec "ko" pour produire une erreur de pipeline

![](/vincitasks/preuves/TP1/B/preuve_TP1_pipeline_fail_ko.png)

### 2.3. Difficultés rencontrées

Lors de cette étape, plusieurs difficultés ont été rencontrées, principalement liées à la configuration du fichier YAML du pipeline.

La première difficulté concernait le copier-coller et l'indentation du code. En effet, le format YAML est particulièrement sensible à l'organisation des espaces et des niveaux d'indentation.

![](/vincitasks/preuves/TP1/B/preuve_TP1_Erreur_pipeline_intendation.png)

Des erreurs de syntaxe ont également été rencontrées lors de l'intégration des modifications précédemment apportées à l'application, notamment des virgules manquantes et des parenthèses mal positionnées.

![](/vincitasks/preuves/TP1/B/preuve_tp1_erreur_pipeline_db.py.png)

Ces erreurs ont entraîné plusieurs échecs lors de l'exécution du workflow.



---

## 3. TP 1C – Industrialisation du pipeline CI

### 3.1. Séparation des jobs et matrice de tests

Le pipeline a ensuite été amélioré afin de séparer les différentes étapes de vérification.

L'objectif de cette organisation est de rendre le workflow plus lisible et de faciliter l'identification des erreurs.

Le pipeline repose désormais sur deux catégories de jobs :

- **Lint :** vérification de la qualité et du respect des conventions du code avec Ruff.
- **Test :** exécution des tests automatisés avec Pytest sur plusieurs versions de Python.

Une matrice de tests permet de vérifier la compatibilité de l'application avec Python 3.11 et Python 3.12.

Le job de tests dépend du job de lint grâce à la propriété `needs`, ce qui permet de s'assurer que les vérifications de qualité du code sont effectuées avant l'exécution des tests.

Le rapport de tests JUnit est également archivé à l'aide de `actions/upload-artifact@v4`, y compris lorsque les tests échouent.

![](/vincitasks/preuves/TP1/C/preuve_tp1_success_pipeline.png)

### 3.2. Mise en place du cache des dépendances

Afin d'améliorer les performances du pipeline, un mécanisme de cache des dépendances Python a été configuré avec `actions/setup-python`.

Ce mécanisme permet de conserver les dépendances déjà téléchargées afin d'éviter de devoir les récupérer intégralement lors de chaque nouvelle exécution.

Les mesures suivantes ont été relevées :

| Configuration | Job lint | Python 3.11 | Python 3.12 |
|---|---:|---:|---:|
| Sans cache | 8 s | 11 s | 13 s |
| Première exécution avec cache | 8 s | 11 s | 12 s |
| Deuxième exécution avec cache | 6 s | 10 s | 12 s |

On constate une amélioration progressive des temps d'exécution, particulièrement sur le job de lint, qui passe de 8 à 6 secondes.

Les gains restent relativement modestes sur les jobs de tests. Cela peut notamment s'expliquer par le fait que les durées globales des jobs ne correspondent pas uniquement au téléchargement des dépendances, mais comprennent également l'initialisation de l'environnement et l'exécution des commandes.

Le principal intérêt du cache est donc de limiter les téléchargements répétitifs et d'améliorer progressivement l'efficacité du pipeline.

### 3.3. Détection des erreurs et rapidité du retour d'information

Un test a été volontairement modifié afin de provoquer un échec dans le pipeline.

L'objectif était de vérifier que GitHub Actions détecte correctement une anomalie et signale l'échec directement sur la Pull Request.

**Temps relevé entre le déclenchement du pipeline et l'apparition de l'erreur : 6 secondes.**

Cette durée est particulièrement importante dans un environnement professionnel.

En effet, plus une erreur est détectée rapidement après l'ajout d'une modification, plus il est facile pour le développeur d'identifier son origine et de la corriger.

Un retour d'information rapide permet également de limiter l'intégration de code défectueux et de réduire le temps consacré à la résolution des problèmes.


### 3.4  Blocage de Pull Request

On a ensuite rajoutée dans les règles de la branch main precedemment créé une verification du ratour de la pipeline.

Si la pipeline arrive en échec, le bouton pour pouvoir effectuer le merge est grissé, il est donc impossible de merge tant qu'il y a des problèmes que la pipeline détecte.

![](/vincitasks/preuves/TP1/C/preuve_tp1_merge_blocked.png)

On a testée en créant une fausse erreur dans le code, que l'on a deja envoyé dans un des branches pour ensuite ouvrir une pull request, ainsi bloquant le merge.

### 3.5. Difficultés rencontrées

La principale difficulté de cette partie concernait la syntaxe et l'indentation du fichier YAML `ci.yml`.

Plusieurs erreurs de configuration ont provoqué des échecs successifs du pipeline.

La structure YAML demande une attention particulière, notamment concernant l'indentation des jobs, des étapes et des propriétés de configuration.

Ces difficultés ont nécessité plusieurs corrections avant d'obtenir un workflow fonctionnel.

![](/vincitasks/preuves/TP1/C/preuve_tp1_erreur_pipeline.png)

### 3.5. Bilan du premier jour

Cette première journée a permis de poser les fondations d'une démarche CI/CD pour le projet VinciTasks.

La protection de la branche principale garantit un meilleur contrôle des modifications, tandis que GitHub Actions permet désormais d'automatiser les vérifications du code.

La mise en place d'une matrice de tests, de plusieurs jobs et du cache des dépendances constitue une première étape vers un pipeline d'intégration continue plus industrialisé.

Les difficultés rencontrées ont également permis de mieux comprendre le fonctionnement de GitHub Actions, la syntaxe YAML et l'importance des tests automatisés dans un processus de développement.

---

## Jour 2 – Build, versionnement et déploiement continu

## 4. TP 2A – Construction et conteneurisation de l'application

### 4.1. Création de l'image Docker

[Voir Dockerfile](/vincitasks/Dockerfile)

La deuxième journée est consacrée à la conteneurisation de l'application VinciTasks avec Docker.

L'objectif est de produire une image Docker permettant d'exécuter l'application dans un environnement isolé et reproductible.

Deux images ont été construites à partir de versions différentes de Python :

- Une première image utilisant `python:3.12`.
- Une seconde image utilisant `python:3.12-slim`.

Les deux images ont été construites localement sous le nom `vincitasks:local`.

![](/vincitasks/preuves/TP2/A/preuve_TP2_lancement%20local_dockerfile.png)

### 4.2. Création du pipeline de déploiement continu (CD)

Après la création et la validation de l'image Docker en local, l'étape suivante consiste à automatiser sa construction et sa publication à l'aide de GitHub Actions.

Pour cela, un nouveau workflow nommé `cd.yml` a été créé dans le répertoire `.github/workflows/`.

L'objectif de ce pipeline est de construire automatiquement l'image Docker de VinciTasks et de la publier sur GitHub Container Registry (GHCR), afin de pouvoir la récupérer et l'utiliser ultérieurement lors des étapes de déploiement.

### 4.2.1. Déclenchement du workflow

Le workflow est configuré pour se déclencher dans deux situations :

- Lors d'un push sur la branche principale `main`.
- Lors de la création ou de l'envoi d'un tag correspondant au format `v*.*.*`, par exemple `v1.0.0`.

Cette configuration permet de construire et publier une image lors des modifications intégrées dans la branche principale, mais également de gérer les publications associées aux versions officielles de l'application.

### 4.2.2. Configuration des permissions

Le pipeline utilise des permissions minimales afin de limiter les accès accordés au workflow.

Deux permissions sont nécessaires :

- `contents: read` : autorise la lecture du contenu du dépôt GitHub.
- `packages: write` : autorise la publication de l'image Docker sur GitHub Container Registry.

Cette approche respecte le principe du moindre privilège, qui consiste à n'accorder que les permissions strictement nécessaires à l'exécution d'une tâche.

### 4.2.3. Construction et publication de l'image

Plusieurs actions GitHub ont été utilisées pour automatiser les différentes étapes du processus :

- **docker/setup-buildx-action@v3 :** permet d'installer et de configurer Docker Buildx, nécessaire notamment à l'utilisation du cache de construction.

- **docker/login-action@v3 :** permet de se connecter à GitHub Container Registry (`ghcr.io`) en utilisant le secret `GITHUB_TOKEN`. Cette authentification permet au pipeline de publier l'image directement sur le registre.

- **docker/metadata-action@v5 :** permet de générer automatiquement les tags de l'image. Deux types de tags sont configurés : un tag basé sur le SHA du commit et un tag correspondant à la version sémantique de l'application.

- **docker/build-push-action@v6 :** permet de construire l'image Docker à partir du Dockerfile, puis de la publier sur GHCR. La variable `APP_VERSION` est transmise au moment de la construction grâce au paramètre `build-args`, afin d'associer une version à l'image produite.

### 4.2.4. Mise en place du cache Docker

Afin d'optimiser les temps de construction, un système de cache Docker a également été configuré.

Deux paramètres sont utilisés :

- `cache-from: type=gha` : permet de récupérer le cache précédemment enregistré dans GitHub Actions.
- `cache-to: type=gha,mode=max` : permet d'enregistrer un cache complet de construction afin de le réutiliser lors des prochaines exécutions.

Ce mécanisme évite de reconstruire inutilement certaines couches de l'image lorsque les éléments correspondants n'ont pas changé.

Il permet ainsi de réduire les temps de build et d'améliorer l'efficacité globale du pipeline.

### 4.2.5. Intégration du workflow dans le dépôt

![](/vincitasks/preuves/TP2/A/preuve_TP2_result_docker_image_pipeline.png)

![](/vincitasks/preuves/TP2/A/preuve_TP2_pipeline_cd_green.png)

Une fois le fichier `cd.yml` configuré, les modifications ont été poussées sur une branche dédiée, puis intégrées à la branche principale au moyen d'une Pull Request.

Cette intégration permet de conserver le processus de validation mis en place lors du premier jour du TP. La CI doit notamment être exécutée avec succès avant la fusion de la Pull Request.

Le pipeline CD constitue ainsi une nouvelle étape dans l'industrialisation du projet VinciTasks : après les vérifications automatiques du code, la construction et la publication de l'image Docker peuvent être automatisées.

[Voir le fichier cd.yml](/vincitasks/.github/workflows/cd.yml)


**Capture d'écran à insérer : Pull Request de fusion du workflow CD**

### 4.3. Comparaison des tailles des images Docker

Les tailles suivantes ont été relevées après la construction des images :

| Image Docker | Taille affichée par Docker | Taille supplémentaire affichée |
|---|---:|---:|
| `python:3.12` | 1,62 Go | 416 Mo |
| `python:3.12-slim` | 196 Mo | 47,3 Mo |

On constate une différence importante entre les deux images.

L'image basée sur `python:3.12-slim` est nettement plus légère que celle basée sur `python:3.12`.

Cette différence s'explique par le fait que la variante Slim est une version allégée de l'image Python standard. Elle contient moins de composants et de dépendances système non indispensables à l'exécution de l'application.

Le recours à une image plus légère présente plusieurs avantages :

- **Réduction de l'espace disque utilisé :** l'image occupe moins de place sur le système.
- **Téléchargements plus rapides :** le transfert de l'image est moins volumineux.
- **Déploiements plus efficaces :** les temps de récupération et de distribution de l'image peuvent être réduits.
- **Réduction de la surface d'attaque :** moins de composants présents dans l'image signifie potentiellement moins de vulnérabilités exploitables.

La variante Slim constitue donc un choix intéressant pour optimiser les images Docker destinées à être utilisées dans un environnement de production.

Il reste toutefois nécessaire de vérifier que toutes les dépendances système indispensables à l'application sont bien présentes.

![](/vincitasks/preuves/TP2/A/preuve_TP2_tailles_dockerfile.png)

## 4.4. Identification de l’image par son digest SHA256

L’image Docker correspondant à la version **1.0.0** de VinciTasks a été publiée sur GitHub Container Registry (GHCR). Son digest SHA256 est le suivant :

**Digest de l’image 1.0.0 :**

```text
sha256:e379e25913f8ce622f66e97434743359a9bbf40170d6c0829dc878a66a28517d
```

Un tag, comme `v1.0.0`, est une étiquette lisible permettant d’identifier une version d’image, mais il peut être modifié pour pointer vers une autre image. À l’inverse, le digest SHA256 est une empreinte unique du contenu de l’image, qui permet de l’identifier précisément et de garantir que la même image est utilisée lors des déploiements.

# 5. TP 2B – Déploiement continu en recette et en production

## 5.1. Configuration des environnements GitHub

Dans cette deuxième partie du TP, l’objectif est de mettre en place un processus de déploiement continu permettant de déployer automatiquement l’application VinciTasks dans deux environnements distincts : la recette et la production.

Pour cela, deux environnements ont été configurés dans les paramètres du dépôt GitHub :

- **recette** : environnement utilisé pour vérifier le bon fonctionnement de l’application après la création de l’image Docker. Il ne nécessite pas d’approbation manuelle.
- **production** : environnement destiné à accueillir la version finale de l’application. Une approbation manuelle est nécessaire avant de lancer le déploiement.

L’environnement de production permet ainsi de conserver un contrôle humain avant toute mise en production. Dans le cadre d'un travail en binôme, l’option *Prevent self-review* permet également d’éviter qu’une personne approuve elle-même son propre déploiement.

Les branches et les tags autorisés ont également été configurés afin de limiter les déploiements aux versions prévues.

![Configuration de l’environnement recette](preuves/TP2/B/preuve_TP2_Environnements_recette.png)

![Configuration de l’environnement production](preuves/TP2/B/preuve_TP2_Environnements_production.png)



## 5.2. Création des scripts de déploiement

[Voir deploy.sh](/vincitasks/scripts/deploy.sh)
[Voir smoke-test.sh](/vincitasks/scripts/smoke-test.sh)

Afin de simplifier et d’automatiser les déploiements, deux scripts ont été créés dans le dossier `scripts/` du projet.

Le premier, `deploy.sh`, est chargé de lancer le conteneur Docker à partir de l’image publiée sur GitHub Container Registry (GHCR). Il utilise une référence précise de l’image afin de garantir que la version déployée correspond bien à celle produite par le pipeline CI/CD.

Le second, `smoke-test.sh`, permet de vérifier que l’application fonctionne correctement après son lancement. Il effectue notamment une requête sur le point d’accès `/health` afin de contrôler que le service est disponible et que la version attendue est bien exécutée.

Le script prévoit plusieurs tentatives espacées de deux secondes, avec un maximum de vingt essais. Cette approche permet de laisser le temps à l’application de démarrer avant de considérer le déploiement comme échoué.

Un fichier `.gitattributes` a également été ajouté avec la règle suivante :

```text
*.sh text eol=lf
```

[Voir .gitattributes](/vincitasks/.gitattributes)

Cette configuration impose le format de fin de ligne LF pour les scripts shell. Elle permet notamment d’éviter les problèmes liés aux fins de ligne CRLF pouvant apparaître lors de l’utilisation de Windows.

## 5.3. Déploiement automatique en recette

[Voir dans cd.yml](/vincitasks/.github/workflows/cd.yml)

Le workflow de déploiement a ensuite été complété avec un premier job dédié à l’environnement de recette.

Ce job dépend de la création de l’image Docker et récupère les informations nécessaires à son déploiement, notamment sa version et son digest.

L’utilisation du digest SHA256 permet de désigner une image de manière immuable. Contrairement à un tag, qui peut être associé à une autre image ultérieurement, le digest identifie précisément le contenu de l’image construite.

Le job `deploy-recette` réalise les opérations suivantes :

1. Récupération du code source.
2. Connexion à GitHub Container Registry.
3. Récupération de l’image Docker à partir de son digest.
4. Exécution du script `deploy.sh`.
5. Exécution du script `smoke-test.sh` pour vérifier le bon fonctionnement de l’application.

Le déploiement en recette constitue donc une première validation automatique avant le passage en production. Si le test de fonctionnement échoue, le pipeline est interrompu et le déploiement en production ne peut pas être lancé.

## 5.4. Déploiement en production avec approbation manuelle

[Voir dans cd.yml](/vincitasks/.github/workflows/cd.yml)

Une fois le déploiement en recette terminé avec succès, le workflow peut passer à l’étape de production.

Le job `deploy-production` dépend à la fois de la création de l’image Docker et de la réussite du déploiement en recette. Il utilise également l’environnement GitHub `production`, ce qui permet d'appliquer les règles d’approbation configurées précédemment.

Avant le lancement du déploiement, GitHub attend donc la validation d’un reviewer autorisé. Cette étape permet de vérifier que la version proposée est bien celle qui doit être mise à disposition en production.

Après approbation, le workflow effectue les mêmes opérations principales que pour la recette :

- Connexion à GHCR.
- Récupération de l’image à partir de son digest SHA256.
- Lancement du conteneur avec le script `deploy.sh`.
- Vérification de l’application avec le script `smoke-test.sh`.

![](/vincitasks/preuves/TP2/B/preuve_TP2_pipeline_deployment.png)

Le recours au même digest pour les deux environnements garantit que l’image testée en recette est exactement celle qui est déployée en production. Cela évite les différences entre les versions utilisées pendant les différentes étapes du processus.

![Attente de l'approbation production](preuves/TP2/B/preuve_TP2_Environnements_review.png)


## 5.5. Résumé du déploiement

Pour faciliter le suivi des déploiements, une synthèse est également générée à la fin du workflow dans le résumé GitHub Actions.

Cette synthèse contient plusieurs informations importantes :

- Le nom de l’image Docker déployée.
- La version de l’application.
- Le commit Git associé au déploiement.
- L’auteur du commit.

Ces informations permettent de retrouver rapidement quelle version de l’application a été mise en production et à partir de quel changement elle a été construite.

Le résumé constitue ainsi une trace du déploiement et facilite le suivi des différentes versions de l’application.

**Capture d’écran à ajouter :**

![Résumé du déploiement](preuves/TP2/B/resume-deploiement.png)

*Figure 5 – Résumé du déploiement affiché dans GitHub Actions.*

## Jour 3 – Sécurité dans le pipeline (secrets, SAST, SCA)

## Jour 4 – DAST, non-régression, performance du pipeline
