# Rapport de TP – CI/CD M1

Nom(s) : Thomas HÖRLING
[Dépôt : https://github.com/ThomasHORLING/vincitasks](https://github.com/ThomasHORLING/vincitasks)

## Jour 1 – Contrôle des changements et premier pipeline

## 1. TP 1A – Dépôt et règles de contribution

### 1.1. Mise en place du dépôt GitHub

Dans un premier temps, on teste le lancement de l'application avec les commandes qui ont été donné dans les consignes:

![](/preuves/TP1/A/preuve_tp1_check_1.png)

Puis, un dépôt GitHub public nommé `vincitasks` a été créé afin d'accueillir le code source de l'application VinciTasks.

Le dépôt a ensuite été initialisé localement avec Git, puis synchronisé avec GitHub sur la branche principale `main`.

Cette première étape permet de centraliser le code source et de disposer d'un historique des modifications. Elle constitue également le point de départ de la mise en place d'un processus de développement collaboratif et sécurisé.

Puis des fichiers CODEOWNERS et pr_pull_template.md sont créé dans le fichier .github, pour but d'assigner des propriétaires a certaines partie du code ainsi que d'avoir un template de commentaire de Pull Request


[Voir template](/.github/pull_request_template.md)
[Voir fichier codeowners](/.github/CODEOWNERS)

![](/preuves/TP1/A/preuve_tp1_pull_template.png)
![](/preuves/TP1/A/preuve_tp1_codeowners.png)

### 1.2. Protection de la branche principale

Afin de sécuriser la branche `main` et d'éviter l'intégration de modifications non vérifiées, plusieurs règles de protection ont été activées sur GitHub.

Les règles retenues sont les suivantes :

![](/preuves/TP1/A/preuve_tp1_protection_branche.png)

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

![Preuve du refus de push direct](/preuves/TP1/A/preuve_tp1_blocage_push.png)

Cette vérification confirme que les modifications ne peuvent plus être intégrées directement dans la branche principale et qu'une Pull Request est désormais nécessaire.

### 1.4. Ajout de la fonctionnalité de priorité

[Voir le fichier db.py](/app/db.py)
[Voir le fichier routes.py](/app/routes.py)

Une nouvelle fonctionnalité a été ajoutée à l'application VinciTasks : la gestion du niveau de priorité des tâches.

Trois niveaux de priorité sont prévus :

- **Basse**
- **Normale**
- **Haute**

La priorité normale est définie comme valeur par défaut lorsqu'aucune priorité particulière n'est renseignée.

Cette évolution nécessite des modifications au niveau de la base de données et de la gestion des routes de l'application, afin de permettre l'enregistrement, la lecture et la validation de la priorité.

![](/preuves/TP1/A/preuve_tp1_ajout_chemin_priority_1.png)
![](/preuves/TP1/A/preuve_tp1_ajout_chemin_priority_2.png)
![](/preuves/TP1/A/preuve_tp1_ajout_priority_db.png)

Des tests doivent également permettre de vérifier le comportement attendu, notamment l'attribution de la priorité par défaut et le rejet d'une valeur invalide.
[Voir le fichier test_tasks.py](/tests/test_tasks.py)

![](/preuves/TP1/A/preuve_tp1_test_priority.png)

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

[Voir ci.yml](/.github/workflows/ci.yml)

L'objectif de ce workflow est d'automatiser les premières vérifications du projet à chaque push sur `main` et lors de l'ouverture ou de la mise à jour d'une Pull Request ciblant cette branche.

Le pipeline comprend notamment les opérations suivantes :

- Récupération du code source avec `actions/checkout`.
- Installation de Python 3.12 avec `actions/setup-python`.
- Installation des dépendances du projet.
- Vérification de la qualité du code avec Ruff.
- Exécution des tests automatisés avec Pytest.
- Génération d'un rapport de tests au format JUnit.

L'automatisation de ces opérations permet de détecter les erreurs avant que les modifications soient intégrées dans la branche principale.

![](/preuves/TP1/B/preuve_TP1_Etapes_pipeline.png)
![](/preuves/TP1/B/preuve_TP1_Etapes_pipeline_2.png)


### 2.2 Test Fail

Après la construction et le bon fonctionnement de la pipeline ci.yml, un test de non fontionnement de la pipeline a été réalisée.
Celui ci a été fait en changeant la parti "ok" du fichier routes.py dans la fonction health avec "ko" pour produire une erreur de pipeline

![](/preuves/TP1/B/preuve_TP1_pipeline_fail_ko.png)

### 2.3. Difficultés rencontrées

Lors de cette étape, plusieurs difficultés ont été rencontrées, principalement liées à la configuration du fichier YAML du pipeline.

La première difficulté concernait le copier-coller et l'indentation du code. En effet, le format YAML est particulièrement sensible à l'organisation des espaces et des niveaux d'indentation.

![](/preuves/TP1/B/preuve_TP1_Erreur_pipeline_intendation.png)

Des erreurs de syntaxe ont également été rencontrées lors de l'intégration des modifications précédemment apportées à l'application, notamment des virgules manquantes et des parenthèses mal positionnées.

![](/preuves/TP1/B/preuve_tp1_erreur_pipeline_db.py.png)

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

![](/preuves/TP1/C/preuve_tp1_success_pipeline.png)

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

![](/preuves/TP1/C/preuve_tp1_merge_blocked.png)

On a testée en créant une fausse erreur dans le code, que l'on a deja envoyé dans un des branches pour ensuite ouvrir une pull request, ainsi bloquant le merge.

### 3.5. Difficultés rencontrées

La principale difficulté de cette partie concernait la syntaxe et l'indentation du fichier YAML `ci.yml`.

Plusieurs erreurs de configuration ont provoqué des échecs successifs du pipeline.

La structure YAML demande une attention particulière, notamment concernant l'indentation des jobs, des étapes et des propriétés de configuration.

Ces difficultés ont nécessité plusieurs corrections avant d'obtenir un workflow fonctionnel.

![](/preuves/TP1/C/preuve_tp1_erreur_pipeline.png)

### 3.5. Bilan du premier jour

Cette première journée a permis de poser les fondations d'une démarche CI/CD pour le projet VinciTasks.

La protection de la branche principale garantit un meilleur contrôle des modifications, tandis que GitHub Actions permet désormais d'automatiser les vérifications du code.

La mise en place d'une matrice de tests, de plusieurs jobs et du cache des dépendances constitue une première étape vers un pipeline d'intégration continue plus industrialisé.

Les difficultés rencontrées ont également permis de mieux comprendre le fonctionnement de GitHub Actions, la syntaxe YAML et l'importance des tests automatisés dans un processus de développement.

---

## Jour 2 – Build, versionnement et déploiement continu

## 4. TP 2A – Construction et conteneurisation de l'application

### 4.1. Création de l'image Docker

[Voir Dockerfile](/Dockerfile)

La deuxième journée est consacrée à la conteneurisation de l'application VinciTasks avec Docker.

L'objectif est de produire une image Docker permettant d'exécuter l'application dans un environnement isolé et reproductible.

Deux images ont été construites à partir de versions différentes de Python :

- Une première image utilisant `python:3.12`.
- Une seconde image utilisant `python:3.12-slim`.

Les deux images ont été construites localement sous le nom `vincitasks:local`.

![](/preuves/TP2/A/preuve_TP2_lancement%20local_dockerfile.png)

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

![](/preuves/TP2/A/preuve_TP2_result_docker_image_pipeline.png)

![](/preuves/TP2/A/preuve_TP2_pipeline_cd_green.png)

Une fois le fichier `cd.yml` configuré, les modifications ont été poussées sur une branche dédiée, puis intégrées à la branche principale au moyen d'une Pull Request.

Cette intégration permet de conserver le processus de validation mis en place lors du premier jour du TP. La CI doit notamment être exécutée avec succès avant la fusion de la Pull Request.

Le pipeline CD constitue ainsi une nouvelle étape dans l'industrialisation du projet VinciTasks : après les vérifications automatiques du code, la construction et la publication de l'image Docker peuvent être automatisées.

[Voir le fichier cd.yml](/.github/workflows/cd.yml)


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

![](/preuves/TP2/A/preuve_TP2_tailles_dockerfile.png)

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

![Configuration de l’environnement recette](/preuves/TP2/B/preuve_TP2_Environnements_recette.png)

![Configuration de l’environnement production](/preuves/TP2/B/preuve_TP2_Environnements_production.png)



## 5.2. Création des scripts de déploiement

[Voir deploy.sh](/scripts/deploy.sh)
[Voir smoke-test.sh](/scripts/smoke-test.sh)

Afin de simplifier et d’automatiser les déploiements, deux scripts ont été créés dans le dossier `scripts/` du projet.

Le premier, `deploy.sh`, est chargé de lancer le conteneur Docker à partir de l’image publiée sur GitHub Container Registry (GHCR). Il utilise une référence précise de l’image afin de garantir que la version déployée correspond bien à celle produite par le pipeline CI/CD.

Le second, `smoke-test.sh`, permet de vérifier que l’application fonctionne correctement après son lancement. Il effectue notamment une requête sur le point d’accès `/health` afin de contrôler que le service est disponible et que la version attendue est bien exécutée.

Le script prévoit plusieurs tentatives espacées de deux secondes, avec un maximum de vingt essais. Cette approche permet de laisser le temps à l’application de démarrer avant de considérer le déploiement comme échoué.

Un fichier `.gitattributes` a également été ajouté avec la règle suivante :

```text
*.sh text eol=lf
```

[Voir .gitattributes](/.gitattributes)

Cette configuration impose le format de fin de ligne LF pour les scripts shell. Elle permet notamment d’éviter les problèmes liés aux fins de ligne CRLF pouvant apparaître lors de l’utilisation de Windows.

## 5.3. Déploiement automatique en recette

[Voir dans cd.yml](/.github/workflows/cd.yml)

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

[Voir dans cd.yml](/.github/workflows/cd.yml)

Une fois le déploiement en recette terminé avec succès, le workflow peut passer à l’étape de production.

Le job `deploy-production` dépend à la fois de la création de l’image Docker et de la réussite du déploiement en recette. Il utilise également l’environnement GitHub `production`, ce qui permet d'appliquer les règles d’approbation configurées précédemment.

Avant le lancement du déploiement, GitHub attend donc la validation d’un reviewer autorisé. Cette étape permet de vérifier que la version proposée est bien celle qui doit être mise à disposition en production.

Après approbation, le workflow effectue les mêmes opérations principales que pour la recette :

- Connexion à GHCR.
- Récupération de l’image à partir de son digest SHA256.
- Lancement du conteneur avec le script `deploy.sh`.
- Vérification de l’application avec le script `smoke-test.sh`.

![](/preuves/TP2/B/preuve_TP2_1.1.0.png)

Le recours au même digest pour les deux environnements garantit que l’image testée en recette est exactement celle qui est déployée en production. Cela évite les différences entre les versions utilisées pendant les différentes étapes du processus.

# 6. TP 2C – Gestion des releases et retour arrière

## 6.1. Mise en place de la Release automatique

[Voir cd.yml](/.github/workflows/cd.yml)

Afin de compléter le pipeline de déploiement continu, un mécanisme de création automatique des Releases GitHub a été ajouté au workflow `cd.yml`.

L'objectif est de pouvoir créer automatiquement une Release lorsqu'une nouvelle version de l'application est publiée sous forme de tag Git.

Pour cela, un job nommé `release` a été ajouté au workflow. Celui-ci est exécuté uniquement lorsque le déclencheur correspond à un tag commençant par `v`, grâce à la condition suivante :

```yaml
if: startsWith(github.ref, 'refs/tags/v')
```

Ce job dépend des étapes précédentes du pipeline, notamment de la construction de l'image Docker ainsi que des déploiements en recette et en production. Cela permet de s'assurer que la Release n'est créée que lorsque les étapes de déploiement ont été réalisées correctement.

Une permission supplémentaire `contents: write` a également été configurée afin d'autoriser GitHub Actions à créer une Release dans le dépôt.

La création de la Release est effectuée à l'aide de la commande suivante :

```yaml
- run: gh release create "$GITHUB_REF_NAME" --generate-notes --verify-tag
  env:
    GH_TOKEN: ${{ secrets.GITHUB_TOKEN }}
```

L'option `--generate-notes` permet de générer automatiquement les notes de version à partir des modifications apportées depuis la dernière Release.

L'option `--verify-tag` permet de vérifier que le tag associé à la Release existe bien.

### 6.1.1. Publication de la version 1.1.0

La version `1.1.0` de VinciTasks a été choisie pour cette nouvelle publication.

Cette version contient notamment la fonctionnalité de gestion des priorités des tâches qui a été développée lors du premier jour du TP.

Le passage de la version `1.0.0` à `1.1.0` correspond à une augmentation mineure.

En effet, cette évolution ajoute une nouvelle fonctionnalité à l'application sans modifier les fonctionnalités déjà existantes.

La version majeure reste donc à `1`, tandis que la version mineure passe de `0` à `1`.

La création de cette Release permet de conserver un historique des versions de l'application et de faciliter leur identification.

![](/preuves/TP2/C/preuve_TP2_Release.png)


---

## 6.2. Mise en place du workflow de retour arrière

[Voir rollback.yml](/.github/workflows/rollback.yml)

Afin de pouvoir réagir rapidement à un problème rencontré en production, un workflow spécifique de retour arrière a été créé.

L'objectif de ce workflow est de pouvoir restaurer une ancienne version de l'application sans devoir reconstruire une nouvelle image Docker.

Pour cela, un fichier `rollback.yml` a été ajouté dans le dossier `.github/workflows/`.

Contrairement au workflow de déploiement classique, celui-ci est déclenché manuellement grâce à `workflow_dispatch`.

Une entrée obligatoire appelée `version` permet de renseigner la version de l'application à restaurer.

Le workflow utilise également l'environnement GitHub `production`. Cela permet de conserver le système d'approbation manuelle déjà configuré précédemment pour les déploiements en production.

### 6.2.1. Vérification et récupération de l'image Docker

Avant de procéder au déploiement, le workflow vérifie que l'image correspondant à la version demandée existe bien sur GitHub Container Registry (GHCR).

L'image utilisée suit le format suivant :

```text
ghcr.io/thomashorling/vincitasks:<version>
```

Une vérification est effectuée avec la commande `docker manifest inspect`.

Si l'image demandée n'existe pas, le workflow affiche une erreur explicite et interrompt son exécution.

Dans le cas contraire, l'image est téléchargée avec la commande `docker pull`.

Cette vérification permet d'éviter de lancer un déploiement avec une version qui n'aurait pas été publiée sur le registre Docker.

### 6.2.2. Déploiement et test de fonctionnement

Une fois l'image récupérée, le workflow utilise les scripts déjà créés lors de la partie TP2B :

- **deploy.sh :** permet de lancer le conteneur Docker à partir de la version demandée.
- **smoke-test.sh :** permet de vérifier que l'application fonctionne correctement après son lancement.

Le test de fumée vérifie notamment que le point d'accès `/health` répond correctement et que la version retournée par l'application correspond bien à celle demandée.

Le script effectue plusieurs tentatives espacées de deux secondes afin de laisser le temps à l'application de démarrer.

Cette organisation permet de réutiliser les mécanismes de déploiement déjà mis en place et de conserver les mêmes vérifications lors d'un déploiement classique ou d'un retour arrière.


---

## 6.3. Exercice d'incident : retour de la version 1.1.0 vers 1.0.0

Afin de vérifier le bon fonctionnement du workflow de retour arrière, un exercice d'incident a été réalisé.

Le scénario consiste à simuler un problème rencontré sur la version `1.1.0` de VinciTasks, qui est déclarée défectueuse par le support.

La décision est alors prise de revenir à la version précédente `1.0.0`, considérée comme la version stable à restaurer.

### 6.3.1. Déclenchement du retour arrière

Dans un premier temps, l'heure de la décision de retour arrière a été relevée.

**Heure de la décision : [À compléter]**

Depuis l'interface GitHub, le workflow `Rollback production` a ensuite été lancé dans l'onglet Actions.

La version `1.0.0` a été renseignée dans le champ obligatoire `version`.

Après le lancement du workflow, GitHub a demandé une approbation pour accéder à l'environnement `production`.

Une fois cette approbation effectuée, le workflow a pu continuer son exécution et procéder au téléchargement de l'image Docker correspondant à la version `1.0.0`.

### 6.3.2. Vérification du retour en production

Après le téléchargement de l'image, le script `deploy.sh` a été exécuté afin de redémarrer l'application avec l'ancienne version.

Le script `smoke-test.sh` a ensuite été lancé afin de vérifier que l'application était de nouveau fonctionnelle.

Le test vérifie notamment que le point d'accès `/health` répond correctement et que la version retournée correspond bien à `1.0.0`.

L'heure de réussite du test de fumée a été relevée :



![](/preuves/TP2/C/preuve_TP2_rollback.png)


### 6.3.3. Mesure du temps de restauration

Dans ce scénario, la version 1.1.0 est déclarée défectueuse par le support. La décision est donc prise de revenir à la version précédente, la 1.0.0, afin de rétablir le bon fonctionnement de l'application en production.

La procédure de retour arrière a été réalisée en suivant les étapes suivantes :

1. La décision de revenir à la version 1.0.0 a été prise à 16h24.
2. Le workflow **Rollback production** a été lancé depuis l'onglet Actions de GitHub, avec la version `1.0.0` en paramètre. Le déploiement a ensuite été approuvé pour l'environnement de production.
3. Une fois le déploiement terminé, le smoke test a été exécuté et a confirmé le bon fonctionnement de l'application à 16h24.

Les horaires relevés permettent de calculer le temps total nécessaire pour retrouver une application fonctionnelle en production.

| Événement | Heure |
|---|---|
| Décision de retour arrière | 16h24 |
| Smoke test réussi | 16h26 |
| Temps total de restauration | 2 min 40 secondes |

Le temps de restauration mesuré est donc de **11 secondes**, mais avec le temps que le deploiement soit acceptée par quelqu'un d'autorisée, le temps final augmente de **2 minutes**. Ce résultat montre que le mécanisme de rollback permet de revenir rapidement à une version fonctionnelle de l'application, mais que le temps principale de la resturation est prise par la temps d'accepter l'action selon less règles.

Deux améliorations pourraient permettre de réduire encore ce temps de restauration :

- **Notification :** Mise en place d'une notification pour prevenir lors d'un besoin d'action humaine pour autoriser le deploiement. Cela permettrais d'identifier et d'executer l'action plus rapidement, ainsi réduisant le temps qu'il soit effectuer. 
- **Optimiser le déploiement :** conserver les images Docker précédentes à disposition et améliorer leur récupération et leur démarrage afin de limiter le temps nécessaire au redéploiement.

Cette expérience montre l'importance de conserver les versions précédentes de l'application et de disposer d'un mécanisme de rollback opérationnel pour limiter l'indisponibilité du service en cas de problème.

## 6.4 Difficultées rencontrées

La mise en place de la pipeline de CD release et l'écriture de la pipeline de rollback a été difficile, beaucoup de recherches ont du être effectuée

Un problème au niveau du Smoke Test a été identifièe, il y avait une erreur dans le script qui a du être corrigée

[Voir smoke-test.sh](/scripts/smoke-test.sh)

## Jour 3 – Sécurité dans le pipeline (secrets, SAST, SCA)



## 7. TP 3A – Détection et gestion des secrets



### Captures du TP3/A

![Résultats de l’analyse Gitleaks](/preuves/TP3/A/preuve_TP3_gitleaks.png)

![Résultats de l’analyse Bandit](/preuves/TP3/A/Preuve_TP3_bandit.png)

### 7.1. Inventaire des secrets avec Gitleaks

Une première analyse du dépôt VinciTasks a été réalisée avec Gitleaks afin d'identifier les secrets susceptibles d'avoir été enregistrés dans le code source ou dans l'historique Git.

La commande utilisée est la suivante :

```bash
gitleaks git -v
```

Gitleaks permet notamment de détecter les clés API, les tokens et les mots de passe qui pourraient être présents dans les fichiers ou dans les anciens commits.

Le résultat obtenu a notamment fait apparaître une alerte concernant le fichier `app/config.py`.

| Fichier et ligne | Règle Gitleaks | Vrai secret ou faux positif ? | Justification |
|---|---|---|---|
| `app/config.py`, ligne 10 (selon le rapport d'analyse) | `generic-api-key` | À considérer comme un vrai secret si la clé est active | Cette valeur correspond à un identifiant associé au stockage. Elle peut permettre d'accéder à un service externe et ne doit donc pas être conservée directement dans le code. |

Cette détection montre qu'il est important de ne pas enregistrer les identifiants sensibles directement dans les fichiers de configuration du projet.

### 7.2. Analyse du code Python avec Bandit

Une seconde analyse a été menée avec Bandit afin de détecter les problèmes de sécurité présents dans le code Python.

La commande utilisée est :

```bash
bandit -r app wsgi.py
```

Contrairement à Gitleaks, Bandit analyse les instructions Python et recherche des pratiques pouvant introduire des vulnérabilités.

Plusieurs alertes ont été relevées :

| Fichier et ligne | Règle Bandit | Description |
|---|---|---|
| `wsgi.py`, ligne 6 | B104 | Utilisation de l'adresse `0.0.0.0`, qui permet à l'application d'écouter sur toutes les interfaces réseau. |
| `app/config.py`, ligne 8 | B105 | Présence d'une chaîne de caractères ressemblant à un mot de passe ou à une clé secrète. |
| `app/config.py`, ligne 10 | B105 | Présence d'une autre chaîne de caractères ressemblant à un secret. |
| `app/routes.py`, ligne 68 | B608 | Construction d'une requête SQL par concaténation de chaînes de caractères. |
| `app/routes.py`, ligne 76 | B506 | Utilisation de `yaml.load` avec un chargeur qui peut être dangereux pour des données non fiables. |

Les deux alertes B105 concernent les valeurs sensibles présentes dans le fichier de configuration.

Gitleaks et Bandit ne détectent donc pas nécessairement les mêmes éléments.

Gitleaks est spécialisé dans la recherche de secrets présents dans les fichiers et dans l'historique Git. Il recherche notamment les mots de passe, les clés API et les tokens qui pourraient avoir été accidentellement publiés.

Bandit, quant à lui, analyse le code Python afin de détecter différentes pratiques pouvant présenter un risque de sécurité. Il peut donc signaler des problèmes qui ne concernent pas directement des secrets, comme la construction de requêtes SQL ou le chargement de fichiers YAML.

Les deux outils sont donc complémentaires : Gitleaks recherche principalement les informations sensibles exposées, tandis que Bandit recherche des vulnérabilités dans le code Python.

**Preuve : résultats de l'analyse Gitleaks**



**Preuve : résultats de l'analyse Bandit**



### 7.3. Procédure de remédiation en cas de fuite de secrets

Avant de modifier le code, une procédure de remédiation a été définie afin de déterminer les actions que l'équipe devrait appliquer si les secrets détectés étaient réellement actifs.

L'objectif est de limiter les conséquences d'une éventuelle fuite et d'empêcher toute utilisation frauduleuse des identifiants exposés.

#### 1. Que faire en premier ?

La première action serait de considérer les secrets comme compromis, car ils ont été enregistrés dans le dépôt Git.

Il faudrait immédiatement :
- Identifier tous les secrets exposés et les services auxquels ils sont associés.
- Identifier les comptes et les ressources qui pourraient être accessibles avec ces identifiants.
- Révoquer ou désactiver les anciennes clés, en priorité celles permettant d'accéder au stockage.
- Générer de nouveaux secrets sécurisés pour remplacer les anciennes valeurs.

#### 2. Dans quel ordre intervenir ?

L'équipe suivrait les étapes suivantes :

| Ordre | Action | Objectif |
|---|---|---|
| 1 | Identifier les secrets exposés et les services concernés. | Connaître l'étendue de la fuite. |
| 2 | Révoquer les anciennes clés et les identifiants compromis. | Empêcher toute utilisation frauduleuse. |
| 3 | Générer de nouveaux secrets. | Remplacer les informations compromises. |
| 4 | Stocker les nouveaux secrets dans des variables d'environnement ou un gestionnaire de secrets. | Éviter de les enregistrer directement dans le code. |
| 5 | Mettre à jour la configuration de l'application et redéployer. | Assurer le fonctionnement avec les nouveaux secrets. |
| 6 | Examiner les journaux d'activité et les accès au stockage. | Vérifier si les anciennes clés ont été utilisées frauduleusement. |
| 7 | Nettoyer le dépôt Git si nécessaire. | Éviter de conserver les secrets dans l'historique. |

#### 3. Qui prévenir ?

Les personnes suivantes devraient être informées :

- **Le responsable technique ou DevOps :** pour coordonner les actions techniques et sécuriser l'application.
- **Le responsable sécurité :** pour évaluer la gravité de l'incident et suivre les investigations.
- **L'équipe de développement :** pour corriger le code et éviter que les secrets soient à nouveau enregistrés.
- **Le responsable du service de stockage :** pour révoquer les clés et vérifier les accès.
- **Le responsable de l'organisation :** pour être informé de l'incident et décider des éventuelles mesures supplémentaires.

Si des données personnelles ont pu être consultées ou compromises, le responsable de la protection des données (DPO) devrait également être prévenu afin d'évaluer les obligations de notification applicables.

#### 4. Comment vérifier qu'aucun usage frauduleux n'a eu lieu ?

L'équipe devrait examiner les journaux d'activité du service de stockage et les historiques d'authentification.

Elle vérifierait notamment :
- Les connexions provenant d'adresses IP inhabituelles.
- Les accès effectués à des horaires inhabituels.
- Les téléchargements ou modifications de fichiers non autorisés.
- Les créations de nouveaux utilisateurs ou de nouvelles clés d'accès.
- Les volumes de données transférés anormalement élevés.
- Les éventuelles tentatives de connexion avec les anciennes clés.

Si aucune activité suspecte n'est détectée, cela ne garantit pas totalement qu'il n'y a pas eu de fraude. Certains services ne conservent pas tous les événements ou peuvent disposer de journaux incomplets.

#### 5. Faut-il réécrire l'historique Git ?

La réécriture de l'historique Git peut être envisagée pour supprimer les secrets des anciens commits, mais elle ne doit pas être considérée comme la première mesure de sécurité.

**Avantages :**
- Supprimer les secrets des anciens commits accessibles dans le dépôt.
- Réduire les risques qu'une personne retrouve les anciennes valeurs dans l'historique.
- Nettoyer le dépôt pour éviter de conserver des informations sensibles.

**Risques :**
- Modifier l'historique peut perturber le travail des développeurs.
- Les autres collaborateurs devront parfois récupérer à nouveau le dépôt.
- Les branches et les Pull Requests peuvent être affectées.
- Des erreurs pendant la manipulation peuvent entraîner une perte de références ou de commits.

**Limites :**

Même après la réécriture de l'historique Git, les secrets peuvent encore exister :
- Dans les clones locaux des collaborateurs.
- Dans les forks du dépôt.
- Dans les sauvegardes.
- Dans les logs de CI/CD.
- Dans les caches ou autres copies du dépôt.

La réécriture de l'historique ne rend donc pas un secret à nouveau sûr. Une clé qui a été exposée doit être considérée comme compromise, même si elle est ensuite supprimée de Git.

La décision retenue serait donc de révoquer d'abord les secrets compromis et de les remplacer. Ensuite, l'équipe pourrait réécrire l'historique Git afin de supprimer les anciennes valeurs, après coordination avec les développeurs et sauvegarde du dépôt.

### Captures complémentaires du TP3/A

![Configuration de sécurité du dépôt](/preuves/TP3/A/Preuve_TP3_code_security.png)

### 7.4. Externalisation des secrets

À la suite de l'inventaire des secrets et de la définition de la procédure de remédiation, la configuration de l'application a été adaptée afin que les informations sensibles ne soient plus stockées directement dans le code.

Pour cela, le fichier `app/config.py` a été modifié afin d'utiliser la fonction `os.environ.get()`.

Cette fonction permet de récupérer une valeur depuis les variables d'environnement du système. Elle permet ainsi de séparer la configuration de l'application du code source.

Les valeurs sensibles doivent désormais être récupérées depuis l'environnement :

```python
SECRET_KEY = os.environ.get("SECRET_KEY", "")

STORAGE_ACCESS_KEY_ID = os.environ.get(
    "STORAGE_ACCESS_ID",
    ""
)

STORAGE_SECRET_ACCESS_KEY = os.environ.get(
    "STORAGE_SECRET_ACCESS_KEY",
    ""
)
```

Les valeurs par défaut vides permettent d'éviter de conserver les anciennes clés directement dans le fichier de configuration.

Cette modification permet de limiter les risques d'exposition des secrets dans le dépôt Git.

[Voir le fichier config.py](/app/config.py)

#### 7.4.1. Configuration du secret dans GitHub

Afin de transmettre la clé de l'application à l'environnement de production, un secret nommé `SECRET_KEY` doit être ajouté dans les paramètres du dépôt GitHub.

La configuration s'effectue depuis :

`Settings → Environments → production → Add secret`

Le secret est ensuite transmis au job `deploy-production` du workflow CD grâce à la propriété `env`.

Cette méthode permet de récupérer la valeur depuis les secrets GitHub sans avoir à l'écrire directement dans le workflow.

#### 7.4.2. Transmission du secret au conteneur Docker

Le script `scripts/deploy.sh` a également été adapté afin de transmettre la variable `SECRET_KEY` au conteneur lors de son lancement.

L'option `-e` de la commande `docker run` permet de transmettre une variable d'environnement au conteneur.

Le job de déploiement en production doit fournir la valeur du secret GitHub à l'étape qui exécute le script.

Cette organisation permet à l'application de récupérer la clé au démarrage sans qu'elle soit intégrée dans l'image Docker.

[Voir le script deploy.sh](/scripts/deploy.sh)

[Voir le workflow cd.yml](/.github/workflows/cd.yml)

**Preuve : configuration du secret dans l'environnement production**



**Preuve : transmission de SECRET_KEY au conteneur**



#### 7.4.3. Vérification du fonctionnement de l'application

Après la modification de la configuration, les tests automatisés doivent être exécutés afin de vérifier que l'application fonctionne toujours correctement.

Les commandes utilisées sont :

```bash
pytest
ruff check .
```

Cette vérification permet de s'assurer que les modifications apportées à la configuration n'ont pas introduit de régression et que le code respecte toujours les règles de qualité définies dans le projet.



### 7.5. Intégration de Gitleaks dans le pipeline CI et dans pre-commit

Pour empêcher l'ajout de nouveaux secrets dans le dépôt, Gitleaks a été intégré à plusieurs étapes du processus de développement.

L'objectif est de détecter les informations sensibles le plus tôt possible, avant leur publication sur GitHub.

#### 7.5.1. Ajout de Gitleaks dans GitHub Actions

Un nouveau workflow nommé `security.yml` a été créé dans le répertoire `.github/workflows/`.

[Voir security.yml](/.github/workflows/security.yml)

Ce workflow permet d'automatiser l'analyse des secrets lors des événements `push` et `pull_request`.

Le job `secrets` utilise Gitleaks afin de rechercher les secrets présents dans le dépôt.

La récupération complète de l'historique Git avec `fetch-depth: 0` permet également de disposer des anciens commits pour l'analyse.

Les permissions du workflow ont été limitées afin de respecter le principe du moindre privilège. Le job dispose uniquement des droits nécessaires à la lecture du dépôt.

#### 7.5.2. Échec du scan après suppression des secrets

Même après la suppression des secrets dans les fichiers actuels, le job Gitleaks peut encore échouer.

Cela s'explique par le fonctionnement de Git : lorsqu'un secret est ajouté dans un commit, sa valeur peut rester présente dans l'historique, même si le fichier a ensuite été modifié.

Gitleaks peut donc retrouver les anciennes valeurs dans les commits précédents.

La suppression d'une valeur dans le dernier état du dépôt ne suffit donc pas nécessairement à faire disparaître toutes les alertes.

#### 7.5.3. Mise en place du fichier .gitleaksignore

Afin de gérer les détections correspondant aux secrets qui ont été révoqués, un fichier `.gitleaksignore` a été ajouté à la racine du dépôt.

[Voir .gitleaksignore](/.gitleaksignore)

Ce fichier permet d'indiquer à Gitleaks les empreintes des détections qui doivent être ignorées.

Chaque empreinte doit correspondre exactement à celle affichée dans le rapport Gitleaks, dans le champ `Fingerprint`.

Un commentaire indiquant la date de révocation a également été ajouté afin de conserver une trace de la raison pour laquelle la détection est ignorée.

Cette méthode permet d'éviter que les mêmes anciennes détections bloquent systématiquement le pipeline.

Il reste toutefois important de rappeler que `.gitleaksignore` ne supprime pas les secrets et ne les révoque pas. Il permet uniquement d'ignorer certaines détections lors des analyses.

![Gitleaks bloque un commit contenant un faux secret](/preuves/TP3/A/Preuve_TP3_rouge_precommit.png)

![Détection Gitleaks en échec](/preuves/TP3/A/Preuve_TP3_rouge_gitleaks.png)

#### 7.5.4. Mise en place de pre-commit

Un fichier `.pre-commit-config.yaml` a été ajouté à la racine du dépôt afin d'intégrer Gitleaks directement au processus de création des commits.

[Voir .pre-commit-config.yaml](/.pre-commit-config.yaml)

L'installation de pre-commit s'effectue avec les commandes suivantes :

```bash
pip install pre-commit
pre-commit install
```

Une fois installé, le hook Gitleaks est exécuté automatiquement lors d'une tentative de commit.

Un test a été réalisé en préparant un faux token GitHub commençant par `ghp_`, suivi de 36 caractères.

L'objectif était de vérifier que Gitleaks détecte le faux token et bloque la création du commit.

Lorsque le secret est détecté, le hook refuse le commit. Cela permet d'empêcher l'ajout accidentel d'un token dans l'historique Git avant même son envoi sur GitHub.



![Paramètres de sécurité du dépôt GitHub](/preuves/TP3/A/Preuve_TP3_code_security.png)

#### 7.5.5. Activation de la protection des secrets sur GitHub

Une vérification des paramètres de sécurité du dépôt a également été effectuée dans :

`Settings → Code security`

L'objectif est d'activer les fonctionnalités de protection des secrets proposées par GitHub, notamment Secret scanning et Push protection lorsque ces options sont disponibles pour le dépôt.

Secret scanning permet de rechercher des secrets connus dans le dépôt, tandis que Push protection peut empêcher l'envoi de certains secrets détectés lors d'un push.



### 7.6. Durcissement des workflows GitHub Actions



Cette étape vise à renforcer la sécurité des workflows GitHub Actions utilisés dans le projet VinciTasks.

L'objectif est de limiter les permissions accordées aux workflows, de réduire les risques liés aux identifiants Git et de mieux contrôler les actions externes utilisées.

#### 7.6.1. Limitation des permissions

Les workflows ont été examinés afin de limiter les permissions accordées à chaque job.

La configuration `permissions: {}` au niveau du workflow permet de ne donner aucun droit par défaut.

Les permissions nécessaires sont ensuite définies directement au niveau des jobs.

Par exemple :
- `contents: read` permet de récupérer le contenu du dépôt.
- `packages: read` permet de récupérer une image depuis GitHub Container Registry.
- `packages: write` permet de publier une image Docker sur GHCR.
- `contents: write` permet notamment de créer une Release GitHub.

Cette organisation permet d'appliquer le principe du moindre privilège en accordant uniquement les permissions nécessaires à chaque étape.

#### 7.6.2. Désactivation de la conservation des identifiants Git

Les étapes utilisant `actions/checkout` ont également été examinées.

Lorsque le job n'a pas besoin de pousser des modifications sur GitHub, l'option suivante est utilisée :

```yaml
with:
  persist-credentials: false
```

Cette option empêche de conserver les identifiants GitHub dans la configuration Git après la récupération du dépôt.

Elle permet ainsi de réduire les risques qu'une commande ou une action exécutée ultérieurement puisse réutiliser ces identifiants.

#### 7.6.3. Épinglage des actions par SHA de commit

Les actions GitHub utilisées dans les workflows ont également été examinées afin de remplacer les références basées uniquement sur des tags par des SHA de commit complets.

Par exemple, une référence de type `actions/checkout@v4` indique une version majeure, mais ne désigne pas aussi précisément un commit qu'un SHA complet.

L'utilisation d'un SHA complet permet de figer précisément le code de l'action utilisé lors de l'exécution du workflow.

Un commentaire indiquant la version correspondante est conservé afin de faciliter la lecture du fichier YAML.

Cette méthode permet de réduire les risques liés à une modification éventuelle d'une référence de version externe.

#### 7.6.4. Vérification des commandes run

Enfin, les commandes exécutées dans les blocs `run:` ont été examinées.

L'objectif est d'éviter d'injecter directement des valeurs provenant d'événements GitHub dans les commandes shell avec des expressions `${{ github.event... }}`.

Lorsque des valeurs doivent être transmises à une commande, elles peuvent être placées dans une propriété `env`, puis récupérées à l'aide de variables d'environnement dans le script.

Cette méthode permet de mieux séparer les expressions GitHub Actions des commandes shell et de limiter les risques d'injection.

[Voir ci.yml](/.github/workflows/ci.yml)

[Voir cd.yml](/.github/workflows/cd.yml)

[Voir rollback.yml](/.github/workflows/rollback.yml)

[Voir security.yml](/.github/workflows/security.yml)

**Preuve : workflows durcis et pipeline de sécurité**



### Autres preuves du TP3/A

![Alerte Dependabot sur une Pull Request](/preuves/TP3/A/preuve_TP3_dependabot_pr.png)

![Alertes Dependabot du dépôt](/preuves/TP3/A/preuve_TP3_dependabot.png)

### 7.7. Difficultés rencontrées

Plusieurs difficultés ont été rencontrées au cours de cette étape, principalement lors de la détection et de la gestion des secrets.

La première difficulté concernait l'installation locale de Gitleaks. Le passage à la version Docker a permis de contourner ce problème.

Une autre difficulté concernait la présence des anciennes valeurs dans l'historique Git. Même après leur suppression des fichiers actuels, Gitleaks pouvait continuer à les détecter dans les anciens commits.

La mise en place de `.gitleaksignore` a également demandé une attention particulière, car les empreintes doivent correspondre exactement à celles fournies par le rapport d'analyse.

Enfin, la configuration des workflows GitHub Actions a nécessité plusieurs adaptations, notamment concernant les permissions, les variables d'environnement et l'épinglage des actions par SHA complet.

### 7.8. Compléter le workflow de sécurité avec les analyses SAST, SCA et image



Le workflow `security.yml` est ensuite complété afin d'étendre les contrôles au-delà de la seule détection des secrets. Des outils complémentaires sont utilisés pour analyser le code source, les dépendances Python et l'image Docker.

Le workflow doit être déclenché dans les situations suivantes :

- Lors d'un `push` sur la branche `main`.
- Lors d'une `pull_request` ciblant `main`.
- Automatiquement chaque lundi à 6 h UTC avec `schedule` et l'expression cron `0 6 * * 1`.
- Manuellement depuis l'onglet Actions grâce à `workflow_dispatch`.

Les contrôles sont séparés en jobs indépendants. En l'absence de dépendance `needs` entre eux, GitHub Actions peut les exécuter en parallèle. Cette organisation permet de lancer plusieurs analyses au même moment et de consulter séparément leurs résultats.

Le workflow est organisé autour des cinq jobs suivants :

| Job | Outil | Rôle | Bloquant ? |
|---|---|---|---|
| `secrets` | Gitleaks | Recherche les secrets dans les fichiers et l'historique Git. | Oui |
| `sast` | Semgrep | Analyse statiquement le code et produit un rapport SARIF. | Non pour les alertes du rapport |
| `bandit` | Bandit | Recherche les mauvaises pratiques de sécurité dans le code Python. | Oui |
| `sca` | pip-audit et Trivy | Vérifie les dépendances Python et les vulnérabilités du système de fichiers. | Oui |
| `image` | Docker et Trivy | Construit et analyse l'image, puis génère un SBOM. | Oui |

![Résultats de l’analyse Semgrep](/preuves/TP3/B/preuve_TP3B_Semgrep.png)

![Résultats Code Scanning](/preuves/TP3/B/preuve_TP3B_code_scanning.png)

#### 7.8.1. Analyse SAST avec Semgrep

Le job `sast` utilise Semgrep dans un conteneur Docker afin d'analyser le code source du projet.

Deux configurations sont utilisées : `p/python`, pour rechercher des problèmes liés au langage Python, et `p/owasp-top-ten`, pour rechercher des problèmes correspondant aux principales catégories de risques applicatifs OWASP.

La commande génère un rapport au format SARIF dans le fichier `semgrep.sarif`. Ce rapport est ensuite transmis à GitHub Code Scanning avec l'action `github/codeql-action/upload-sarif`.

La permission `security-events: write` est nécessaire pour autoriser le dépôt du rapport dans l'onglet Security de GitHub.

Cette étape permet de centraliser les résultats de l'analyse dans GitHub et, selon la configuration, de les afficher directement dans les Pull Requests.

[Voir le workflow security.yml](/.github/workflows/security.yml)

![Résultat du job Bandit dans le pipeline](/preuves/TP3/B/preuve_TP3B_bandit_pipeline.png)

#### 7.8.2. Analyse du code Python avec Bandit

Le job `bandit` installe l'outil Bandit puis lance l'analyse avec la commande suivante :

```bash
bandit -r app wsgi.py --severity-level medium
```

L'option `-r` permet d'analyser récursivement le répertoire `app`, tandis que `wsgi.py` est également analysé. Le seuil `medium` demande à Bandit de retenir les alertes de gravité moyenne ou élevée.

Cette analyse reprend les problèmes identifiés lors de l'inventaire initial, notamment l'écoute sur toutes les interfaces réseau, la construction d'une requête SQL par concaténation et l'utilisation de `yaml.load` avec un chargeur non sûr pour des données non fiables.

Le job est configuré comme bloquant : si Bandit retourne un code d'erreur, le contrôle échoue et le résultat peut empêcher la validation de la Pull Request lorsque le status check est rendu obligatoire.

| Fichier | Règle Bandit | Problème identifié | Gravité |
|---|---|---|---|
| `wsgi.py`, ligne 6 | B104 | Écoute sur `0.0.0.0`, donc sur toutes les interfaces réseau. | À confirmer dans la sortie Bandit |
| `app/config.py`, ligne 8 | B105 | Valeur ressemblant à un secret codée en dur. | À confirmer dans la sortie Bandit |
| `app/config.py`, ligne 10 | B105 | Valeur ressemblant à un secret codée en dur. | À confirmer dans la sortie Bandit |
| `app/routes.py`, ligne 62 (rapport initial) | B608 | Construction d'une requête SQL par concaténation. | À confirmer dans la sortie Bandit |
| `app/routes.py`, ligne 69 (dépôt consulté) | B506 | Utilisation de `yaml.load` avec `yaml.Loader`. | À confirmer dans la sortie Bandit |

Les numéros de ligne peuvent évoluer lorsque le code est modifié. Les gravités définitives doivent être reprises depuis le rapport de l'exécution réellement effectuée, et non déduites uniquement du code source.

[Voir le fichier routes.py](/app/routes.py)

**Preuve : résultat du job Bandit dans GitHub Actions**



![Résultats de l’analyse SCA](/preuves/TP3/B/preuve_Tp3B_SCA.png)

#### 7.8.3. Analyse des dépendances avec pip-audit et Trivy

Le job `sca` réalise une analyse des dépendances du projet à l'aide de deux outils complémentaires.

La première vérification est effectuée avec `pip-audit` :

```bash
pip-audit -r requirements.txt
```

Cette commande examine les dépendances Python déclarées dans `requirements.txt` et recherche les versions associées à des vulnérabilités connues. Lorsqu'une vulnérabilité est identifiée, l'outil fournit notamment le paquet concerné et l'identifiant de la vulnérabilité, par exemple un identifiant CVE lorsqu'il est disponible.

Une deuxième analyse est effectuée avec Trivy en mode `fs`, c'est-à-dire sur le système de fichiers du dépôt. Les paramètres retenus ciblent les vulnérabilités de sévérité `HIGH` et `CRITICAL`, ignorent celles pour lesquelles aucun correctif n'est disponible avec `ignore-unfixed: true`, et utilisent `exit-code: "1"` pour faire échouer le job lorsqu'une vulnérabilité correspondant aux critères est trouvée.

Le fichier `requirements.txt` du dépôt contient notamment Flask, Werkzeug, Jinja2, Gunicorn, PyYAML et Requests. Les versions déclarées doivent donc être vérifiées par les outils au moment de l'exécution : il ne faut pas déduire la présence d'une CVE sans consulter le résultat de `pip-audit` ou de Trivy.

[Voir requirements.txt](/requirements.txt)

**Preuve : résultats de pip-audit et Trivy dans le job SCA**



#### 7.8.4. Construction et analyse de l'image Docker

Le job `image` commence par construire l'image à partir du `Dockerfile` du projet. L'image est identifiée avec le SHA du commit afin de pouvoir associer le résultat de l'analyse à une version précise du code.

Trivy analyse ensuite cette image en recherchant les vulnérabilités de sévérité `HIGH` et `CRITICAL`. Le paramètre `ignore-unfixed: true` permet d'ignorer les vulnérabilités sans correctif disponible. Avec `exit-code: "1"`, une vulnérabilité correspondant à ces critères rend le job bloquant.

Une deuxième exécution de Trivy génère un SBOM au format CycloneDX dans le fichier `sbom.cdx.json`. Un SBOM, ou Software Bill of Materials, est un inventaire des composants présents dans l'image, notamment les bibliothèques et dépendances utilisées.

Le fichier est ensuite archivé comme artefact GitHub Actions avec une durée de conservation de 90 jours. Il peut ainsi être téléchargé depuis la page de l'exécution du workflow pour conserver une trace des composants de l'image analysée.

[Voir le Dockerfile](/Dockerfile)

**Preuve : construction et scan de l'image Docker**



**Preuve : génération et archivage du fichier SBOM**



#### 7.8.5. Épinglage des actions et alertes GitHub Advanced Security

Après l'ajout des nouveaux jobs, le bot `github-advanced-security` a commenté la Pull Request pour signaler plusieurs références d'actions GitHub utilisant des tags de version modifiables.

La règle signalée est `github-actions-mutable-action-tag`. Elle indique qu'une référence telle que `@v3` ou `@v4` peut théoriquement être déplacée vers un autre commit par le propriétaire de l'action. Dans ce cas, le code exécuté pourrait changer sans modification du fichier YAML du dépôt.

Pour limiter ce risque, les actions externes doivent être référencées par un SHA complet de 40 caractères, avec un commentaire indiquant la version correspondante. Il faut utiliser le SHA propre à chaque action et vérifier qu'il correspond bien à la version indiquée.

Le bot a notamment signalé les références utilisées pour l'envoi du rapport SARIF, les scans Trivy et l'archivage du SBOM. Ces alertes concernent la sécurisation de la chaîne d'approvisionnement du workflow ; elles ne correspondent pas à des CVE détectées dans l'application VinciTasks.

Les images Docker utilisées directement dans des commandes `docker run`, comme Semgrep ou Gitleaks, sont également référencées par des tags dans la configuration. Pour renforcer la reproductibilité, elles peuvent être épinglées par digest SHA-256 après vérification du digest officiel.

**Preuve : commentaires de github-advanced-security sur les tags d'actions modifiables**



### Captures du TP3/B – contrôles de fusion

![Status checks du pipeline](/preuves/TP3/B/preuve_TP3B_status_check.png)

### 7.9. Rendre les contrôles de sécurité obligatoires sur main

Cette dernière étape consiste à rendre certains contrôles de sécurité obligatoires avant toute intégration d'une Pull Request dans la branche `main`.

Les status checks à rendre obligatoires sont ceux correspondant aux jobs suivants :

- `secrets` : détection des secrets avec Gitleaks.
- `bandit` : analyse de sécurité du code Python.
- `sca` : analyse des dépendances avec pip-audit et Trivy.
- `image` : construction, scan de l'image Docker et génération du SBOM.

Le job `sast` produit un rapport destiné à Code Scanning. Selon la consigne, il n'est pas ajouté à la liste des contrôles bloquants.

Pour configurer ces règles, il faut ouvrir les paramètres du dépôt GitHub, accéder à la protection de la branche `main` ou à la règle correspondante dans les Rulesets, activer l'exigence de réussite des status checks, puis sélectionner les quatre contrôles demandés.

Les contrôles doivent d'abord avoir été exécutés au moins une fois pour apparaître dans la liste des status checks disponibles. Il faut ensuite enregistrer la règle et vérifier qu'une Pull Request ne peut pas être fusionnée lorsque l'un des contrôles obligatoires échoue.



![Résultats Code Scanning](/preuves/TP3/B/preuve_TP3B_code_scanning.png)

#### 7.9.1. Exécution sur le code actuel et analyse des résultats

Le workflow doit être lancé sur l'état actuel du projet afin de vérifier que les outils détectent bien les problèmes présents. La consigne prévoit que cette première exécution échoue : ce résultat permet de vérifier que les contrôles bloquants fonctionnent réellement et qu'ils ne se contentent pas de terminer systématiquement avec succès.

Les analyses initiales réalisées précédemment ont déjà identifié plusieurs éléments à examiner :

| Outil | Règle ou détection | Fichier concerné | Sévérité / statut |
|---|---|---|---|
| Gitleaks | `generic-api-key` | `app/config.py`, ligne 10 dans le rapport initial | Secret à traiter comme réel tant que sa révocation n'est pas confirmée ; sévérité non fournie dans le rapport initial |
| Bandit | B104 | `wsgi.py`, ligne 6 dans le rapport initial | Gravité exacte à reprendre dans la sortie Bandit |
| Bandit | B105 | `app/config.py`, lignes 8 et 10 dans le rapport initial | Gravité exacte à reprendre dans la sortie Bandit |
| Bandit | B608 | `app/routes.py`, ligne 68 dans le rapport initial | Gravité exacte à reprendre dans la sortie Bandit |
| Bandit | B506 | `app/routes.py`, ligne 76 dans le rapport initial | Gravité exacte à reprendre dans la sortie Bandit |
| GitHub Advanced Security / Semgrep | `github-actions-mutable-action-tag` | `.github/workflows/security.yml` | Avertissement de sécurité sur des références d'actions modifiables ; ce n'est pas une CVE de l'application |

Les résultats de `pip-audit`, de Trivy et les éventuelles nouvelles alertes Semgrep doivent être ajoutés à ce tableau après consultation des journaux de l'exécution. Pour chaque vulnérabilité de dépendance, il faut relever le nom du paquet, la version concernée, l'identifiant CVE lorsqu'il est fourni et la sévérité indiquée par l'outil. Aucune CVE ne doit être ajoutée au rapport sans avoir été effectivement affichée par l'analyse.

Il faut également distinguer les alertes historiques déjà identifiées des résultats de la nouvelle exécution. Les numéros de ligne et les résultats peuvent changer si le code a été modifié entre les analyses.

#### 7.9.2. État du dépôt et vérifications restantes

Lors de la consultation du dépôt public `vincitasks` sur la branche `main`, le fichier `security.yml` publié contenait encore le job Gitleaks avec les déclencheurs `push` et `pull_request`. Le workflow complet avec les cinq jobs et les déclencheurs hebdomadaire et manuel n'était donc pas encore visible sur cette branche au moment de la vérification.

Le fichier `requirements.txt` et le `Dockerfile` sont bien présents à la racine du dépôt. La consultation du code publié montre également que `app/config.py` contient encore des valeurs par défaut ressemblant à des identifiants de stockage. Elles ne sont pas reproduites dans ce rapport. Si ces valeurs correspondent à de véritables identifiants, elles doivent être considérées comme exposées, révoquées et remplacées ; leur simple suppression du fichier ne suffit pas. Le code publié contient aussi la construction d'une requête SQL par concaténation dans `app/routes.py` et l'utilisation de `yaml.load` avec `yaml.Loader`, deux éléments déjà signalés lors de l'analyse Bandit.

En revanche, les résultats effectifs de la nouvelle exécution (Semgrep, Bandit, pip-audit et Trivy) ainsi que la sélection définitive des status checks doivent être confirmés dans GitHub avant de considérer l'étape comme terminée. Les éventuelles CVE et leur sévérité doivent être copiées depuis les rapports des outils après exécution.

Cette distinction est importante pour que le rapport présente fidèlement les opérations réellement réalisées et ne confonde pas une configuration préparée avec une configuration déjà publiée et vérifiée.

## Captures d’écran du TP3

Toutes les captures fournies sont référencées ci-dessous avec un chemin commençant par `/preuves/`, depuis la racine du dépôt.

### TP3/A – Secrets, configuration et contrôles du dépôt

![Résultats de l’analyse Bandit](/preuves/TP3/A/Preuve_TP3_bandit.png)

![Configuration Code Security du dépôt](/preuves/TP3/A/Preuve_TP3_code_security.png)

![Alerte Dependabot sur une Pull Request](/preuves/TP3/A/preuve_TP3_dependabot_pr.png)

![Alertes Dependabot du dépôt](/preuves/TP3/A/preuve_TP3_dependabot.png)

![Résultats de l’analyse Gitleaks](/preuves/TP3/A/preuve_TP3_gitleaks.png)

![Détection Gitleaks en échec](/preuves/TP3/A/Preuve_TP3_rouge_gitleaks.png)

![Blocage d’un commit par pre-commit](/preuves/TP3/A/Preuve_TP3_rouge_precommit.png)

### TP3/B – Pipeline SAST, SCA, image Docker et contrôles de fusion

![Résultat Bandit dans le pipeline](/preuves/TP3/B/preuve_TP3B_bandit_pipeline.png)

![Blocage de la fusion d’une Pull Request](/preuves/TP3/B/preuve_TP3B_Blocage_Merge.png)

![Résultats GitHub Code Scanning](/preuves/TP3/B/preuve_TP3B_code_scanning.png)

![Analyse de l’image Docker](/preuves/TP3/B/preuve_TP3B_Image_docker.png)

![Résultats de l’analyse SCA](/preuves/TP3/B/preuve_Tp3B_SCA.png)

![Résultats de l’analyse Semgrep](/preuves/TP3/B/preuve_TP3B_Semgrep.png)

![Status checks du pipeline](/preuves/TP3/B/preuve_TP3B_status_check.png)

### TP3/C – Pipeline de sécurité

![Pipeline de sécurité TP3/C au vert](/preuves/TP3/C/Preuve_TP3C_Pipeline%20s%C3%A9curit%C3%A9%20en%20vert.png)

## Synthèse des problèmes de sécurité détectés

Le tableau ci-dessous regroupe les problèmes relevés dans les analyses Gitleaks, Bandit, pip-audit et Trivy, ainsi que l’avertissement relatif aux actions GitHub modifiables. Les versions correctives sont celles indiquées dans les résultats fournis.

| Outil | Fichier / composant | Identifiant | Problème détecté | Sévérité / statut | Correction ou action indiquée |
|---|---|---|---|---|---|
| Gitleaks | `app/config.py`, ligne 10 (rapport initial) | `generic-api-key` | Valeur ressemblant à un identifiant associé au stockage, potentiellement utilisable pour accéder à un service externe. | À traiter comme un secret réel tant que sa révocation n’est pas confirmée. | Révoquer/remplacer la clé si elle est active, la stocker dans un secret ou une variable d’environnement et examiner l’historique Git. |
| Bandit | `wsgi.py:6` | B104 | Écoute sur `0.0.0.0`, donc sur toutes les interfaces réseau. | Medium dans le récapitulatif des résultats. | Restreindre l’interface d’écoute selon le contexte de déploiement. |
| Bandit | `app/config.py:8` | B105 | Chaîne ressemblant à un mot de passe ou à une clé secrète codée en dur. | Alerte présente dans l’inventaire initial ; gravité non précisée dans le récapitulatif final. | Externaliser la valeur dans une variable d’environnement ou un gestionnaire de secrets. |
| Bandit | `app/config.py:10` | B105 | Autre chaîne ressemblant à un secret codé en dur. | Alerte présente dans l’inventaire initial ; gravité non précisée dans le récapitulatif final. | Externaliser la valeur et révoquer le secret s’il est réel et actif. |
| Bandit | `app/routes.py:68` (rapport initial) | B608 | Construction d’une requête SQL par concaténation de chaînes, pouvant entraîner une injection SQL. | Medium dans le récapitulatif des résultats. | Utiliser des requêtes paramétrées plutôt que concaténer les valeurs. |
| Bandit | `app/routes.py:76` (rapport initial) | B506 | Utilisation de `yaml.load()` avec `yaml.Loader`, pouvant permettre le chargement d’objets Python dangereux depuis des données non fiables. | Medium dans le récapitulatif des résultats. | Utiliser un chargement sûr adapté aux données non fiables. |
| pip-audit | Flask `3.0.3` | `PYSEC-2026-2151` | Vulnérabilité signalée dans Flask. | Sévérité non fournie dans l’extrait. | Version corrective indiquée : `3.1.3`. |
| pip-audit | Werkzeug `3.0.3` | `PYSEC-2026-2045` | Vulnérabilité signalée dans Werkzeug. | Sévérité non fournie dans l’extrait. | Version corrective indiquée : `3.0.6`. |
| pip-audit | Werkzeug `3.0.3` | `PYSEC-2026-1860` | Vulnérabilité signalée dans Werkzeug. | Sévérité non fournie dans l’extrait. | Version corrective indiquée : `3.0.6`. |
| pip-audit | Werkzeug `3.0.3` | `PYSEC-2026-2046` | Vulnérabilité signalée dans Werkzeug. | Sévérité non fournie dans l’extrait. | Version corrective indiquée : `3.1.4`. |
| pip-audit | Werkzeug `3.0.3` | `PYSEC-2026-2044` | Vulnérabilité signalée dans Werkzeug. | Sévérité non fournie dans l’extrait. | Version corrective indiquée : `3.1.5`. |
| pip-audit | Werkzeug `3.0.3` | `PYSEC-2026-2320` | Vulnérabilité signalée dans Werkzeug. | Sévérité non fournie dans l’extrait. | Version corrective indiquée : `3.1.6`. |
| pip-audit | Werkzeug `3.0.3` | `PYSEC-2026-3417` | Vulnérabilité signalée dans Werkzeug. | Sévérité non fournie dans l’extrait. | Version corrective indiquée : `3.0.6`. |
| pip-audit | Werkzeug `3.0.3` | `PYSEC-2026-4312` | Vulnérabilité signalée dans Werkzeug. | Sévérité non fournie dans l’extrait. | Version corrective indiquée : `3.1.9`. |
| pip-audit | Jinja2 `3.1.4` | `PYSEC-2026-1475` | Vulnérabilité signalée dans Jinja2. | Sévérité non fournie dans l’extrait. | Version corrective indiquée : `3.1.5`. |
| pip-audit | Jinja2 `3.1.4` | `PYSEC-2026-1472` | Vulnérabilité signalée dans Jinja2. | Sévérité non fournie dans l’extrait. | Version corrective indiquée : `3.1.5`. |
| pip-audit | Jinja2 `3.1.4` | `PYSEC-2026-1471` | Vulnérabilité signalée dans Jinja2. | Sévérité non fournie dans l’extrait. | Version corrective indiquée : `3.1.6`. |
| pip-audit | Requests `2.31.0` | `PYSEC-2026-1873` | Vulnérabilité signalée dans Requests. | Sévérité non fournie dans l’extrait. | Version corrective indiquée : `2.32.0`. |
| pip-audit | Requests `2.31.0` | `PYSEC-2026-1872` | Vulnérabilité signalée dans Requests. | Sévérité non fournie dans l’extrait. | Version corrective indiquée : `2.32.4`. |
| pip-audit | Requests `2.31.0` | `PYSEC-2026-2275` | Vulnérabilité signalée dans Requests. | Sévérité non fournie dans l’extrait. | Version corrective indiquée : `2.33.0`. |
| Trivy | Bibliothèque système `libzstd1` | `CVE-2026-124851` | Vulnérabilité de divulgation d’informations liée à un tampon non initialisé dans Zstandard. Version installée : `1.5.7+dfsg-1`. | HIGH. | Version corrigée indiquée : `1.5.7+dfsg-1+deb13u1`. |
| Trivy | `app/config.py:13` | `aws-access-key-id` | Valeur ressemblant à une clé d’accès AWS intégrée comme valeur par défaut d’une variable d’environnement. | CRITICAL. | Si la clé est réelle, la révoquer immédiatement, en générer une nouvelle et examiner les accès associés. Ne pas recopier la valeur dans le rapport. |
| GitHub Advanced Security | `.github/workflows/security.yml` et références d’actions | `github-actions-mutable-action-tag` | Certaines actions externes sont référencées par des tags modifiables (`@v3`, `@v4`, etc.). Le code exécuté pourrait changer sans modification du workflow. | Avertissement de sécurisation de la chaîne d’approvisionnement ; ce n’est pas une CVE de l’application. | Épingler chaque action sur un SHA complet vérifié et conserver un commentaire indiquant la version. |
| Analyse de couverture | Pipeline de sécurité | DAST absent | Aucun contrôle DAST automatisé n’est identifié dans les workflows examinés. | Contrôle manquant, pas une vulnérabilité applicative confirmée. | Ajouter OWASP ZAP après le déploiement en environnement de recette. |

### Précisions sur le décompte des résultats

- Le récapitulatif fourni indique **25 occurrences pip-audit** et **17 avis distincts**.
- La liste détaillée reproduite dans le même document contient **14 identifiants PYSEC distincts** : 1 pour Flask, 7 pour Werkzeug, 3 pour Jinja2 et 3 pour Requests.
- Le document source annonce également **22 problèmes ou avis distincts** : 3 Bandit + 17 avis pip-audit + 1 CVE système + 1 secret. Ce total reprend donc le chiffre de 17 avis pip-audit du récapitulatif, alors que la liste détaillée visible en énumère 14. Cette différence est signalée ici plutôt que corrigée sans disposer du rapport brut complet.
- L’inventaire Bandit initial mentionne aussi deux alertes B105 dans `app/config.py`. Le récapitulatif final des trois problèmes Medium ne les reprend pas dans son décompte. Elles restent donc listées séparément ci-dessus.
- Les niveaux de sévérité des avis pip-audit ne figurent pas dans l’extrait fourni : aucune sévérité HIGH ou CRITICAL ne leur est attribuée ici.
- Les lignes peuvent évoluer lorsque le code est modifié ; les références de ligne doivent être rapprochées du rapport correspondant à chaque exécution.

## Tableau de conformité des règles de sécurité – VinciTasks

| Règle | Contrôle automatisé | Où dans le pipeline | Preuve produite | Limite ou risque résiduel |
|---|---|---|---|---|
| **R1 – Gestion des secrets** | Gitleaks recherche les secrets exposés dans le code source et l'historique Git. | Workflow de sécurité – job `secrets`. | Rapport et logs Gitleaks. | La révocation sous 24 h reste une action manuelle. |
| **R2 – Revue de code** | Les Pull Requests permettent la revue des modifications avant leur intégration. | Déclenchement sur `pull_request` vers `main`. | Pull Requests, commentaires et approbations GitHub. | Il faut imposer une approbation par une personne distincte grâce aux règles de protection de branche. |
| **R3 – Vulnérabilités des dépendances** | `pip-audit` analyse les dépendances Python et Trivy analyse les vulnérabilités des images et du système. | Jobs `sca` et `image`. | Rapports pip-audit et Trivy. | Vérifier que les vulnérabilités HIGH et CRITICAL avec correctif bloquent bien le pipeline. |
| **R4 – Analyse de sécurité du code** | Semgrep et Bandit réalisent une analyse statique du code source (SAST). | Jobs `sast` et `bandit`. | Rapport SARIF Semgrep et résultats Bandit. | Les faux positifs sont possibles. Les seuils de blocage doivent être configurés. |
| **R5 – Sécurité des conteneurs** | Utilisation d'une image Docker minimale, exécution en non-root et analyse de l'image avec Trivy. | Dockerfile et job `image`. | Dockerfile, logs Docker et rapport Trivy. | L'image doit être régulièrement mise à jour et analysée. |
| **R6 – Inventaire logiciel (SBOM)** | Trivy génère un inventaire des composants logiciels de l'image Docker. | Job `image` – étape de génération du SBOM. | Fichier SBOM conservé comme artefact GitHub Actions. | Vérifier la génération pour chaque version livrée et la durée de conservation des artefacts. |
| **R7 – Moindre privilège** | Utilisation d'un utilisateur non-root dans le conteneur et stockage des secrets dans les secrets GitHub ou variables d'environnement sécurisées. | Dockerfile, configuration de l'application et workflows GitHub Actions. | Dockerfile et configuration des secrets et permissions GitHub. | Vérifier les permissions du `GITHUB_TOKEN` et limiter les droits des comptes techniques. |
| **R8 – Gestion des dérogations** | Documentation des exceptions dans `.trivyignore` avec identifiant, justification, validation et date d'expiration. | Fichier `.trivyignore` à la racine du dépôt. | Fichier `.trivyignore` contenant une exception fictive commentée. | L'exception est uniquement pédagogique. Le contrôle de la date d'expiration reste manuel avec le format classique `.trivyignore`. |
| **R9 – Tests dynamiques (DAST)** | Aucun contrôle DAST n'est actuellement identifié dans les workflows examinés. | À ajouter dans `.github/workflows/` après le déploiement en recette. | Aucun rapport DAST automatisé actuellement identifié. | Ajouter OWASP ZAP pour tester l'application déployée en recette avant la mise en production. |
| **R10 – Conservation des preuves** | GitHub Actions conserve les journaux d'exécution et les artefacts des workflows. | Onglet Actions du dépôt et étape de publication des artefacts. | Logs des jobs, rapports de sécurité et SBOM. | Vérifier que la durée de conservation des journaux et artefacts atteint au moins 90 jours. |



## Jour 4 – DAST, non-régression, performance du pipeline
