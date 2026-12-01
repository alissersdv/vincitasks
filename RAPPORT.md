# Rapport CI/CD – VinciTasks

## Jour 1 – Contrôle des changements et premier pipeline CI

### TP 1A – Dépôt et règles de contribution

#### Étape 1 – Initialisation du dépôt

Le dépôt public VinciTasks a été créé sur GitHub.

- Dépôt : https://github.com/alissersdv/vincitasks
- Système d'exploitation : Linux
- Version de Python : 3.12.3
- Environnement virtuel : `.venv`
- Branche principale : `main`


**Résultats des vérifications initiales :**

| Vérification | Résultat |
|---|---|
| Pytest | 6 tests réussis |
| Durée des tests | 0,16 seconde |
| Ruff | All checks passed! |

![alt text](captures/image.png)

#### Étape 2 – Règles de contribution

Une branche `chore/regles-contribution` a été créée afin
de mettre en place les règles de contribution.

Un modèle de Pull Request a été ajouté dans le dossier
`.github/` afin de standardiser les demandes de fusion.

Ce modèle permet de documenter :

- La raison de la modification.
- Les changements apportés.
- Les tests réalisés.
- Les impacts sur la sécurité.


#### Étape 3 – Protection de la branche main

Un Ruleset GitHub a été configuré afin de protéger
la branche principale `main`.

| Règle | Justification |
|---|---|
| Restrict deletions | Empêcher la suppression accidentelle de la branche principale. |
| Block force pushes | Empêcher la réécriture de l'historique Git. |
| Require a pull request before merging | Interdire les modifications directes de la branche principale. |
| Dismiss stale pull request approvals | Invalider les approbations précédentes lorsque de nouveaux commits sont ajoutés. |
| Require conversation resolution before merging | Garantir la résolution des commentaires avant la fusion. |
| Bypass list vide | Empêcher le contournement des règles de protection. |


Voici le fichier exporté depuis GitHub contenant la configurationdu Ruleset de protection de la branche `main` :

[Consulter la configuration Protection-main.json](./preuves/Protection-main.json)

La règle `Restrict updates` a été désactivée car elle
empêchait également la fusion des Pull Requests.

#### Étape 4 – Vérification de la protection

Un commit de test a été créé directement sur la branche
`main` afin de vérifier le fonctionnement des règles.

```bash
git commit --allow-empty -m "test: verification protection main"
git push origin main
```

La tentative de push a été refusée par GitHub.

**Message d'erreur obtenu :**

![alt text](captures/image-1.png)

Ce résultat confirme qu'il est obligatoire de passer
par une Pull Request pour modifier la branche principale.

Le commit local de test a ensuite été annulé :

```bash
git reset --keep origin/main
```

**Capture d'écran du refus :**

![Refus du push direct sur main](captures/image-1.png)

#### Étape 5 – Ajout de la priorité des tâches

Une nouvelle branche a été créée :

```bash
git switch -c feat/priorite-taches
```

L'objectif était d'ajouter un champ `priority` permettant
de définir la priorité d'une tâche.

##### Modifications apportées

| Fichier | Modification |
|---|---|
| `app/db.py` | Ajout de la colonne priority dans la base de données. |
| `app/routes.py` | Validation et restitution de la priorité dans l'API. |
| `tests/test_tasks.py` | Ajout de deux tests unitaires. |

Les valeurs autorisées sont :

- `basse`
- `normale`
- `haute`

La valeur par défaut est `normale`.

Une priorité invalide entraîne une réponse HTTP 400.

##### Tests unitaires ajoutés

| Test | Objectif | Résultat |
|---|---|---|
| `test_default_priority` | Vérifier la priorité par défaut. | PASSED |
| `test_invalid_priority` | Vérifier le refus d'une priorité invalide. | PASSED |

##### Résultats des vérifications
![alt text](captures/image-2.png)

Une erreur Ruff W292 concernant l'absence de retour
à la ligne en fin de fichier a été détectée puis corrigée
avec la commande suivante :

```bash
ruff check tests/test_tasks.py --fix
```

##### Conventional Commits

Les modifications ont été réparties en deux commits :

| Identifiant | Message |
|---|---|
| `be5e0b4` | feat: ajout du champ priorite |
| `08103db` | test: ajout des tests du champ priorite |

##### Pull Request

- Branche source : `feat/priorite-taches`
- Branche cible : `main`
- Pull Request : [#3 – Ajout du champ priorité](https://github.com/alissersdv/vincitasks/pull/3)
- Commit de fusion : `8a84fb4`
- Statut : fusionnée avec succès

#### Étape 6 – Bilan du TP 1A

La branche principale est désormais protégée contre
les push directs.

Les modifications doivent passer par une Pull Request,
ce qui permet de contrôler les changements avant de faire leur
intégration dans la branche main.

L'application VinciTasks dispose désormais de huit
tests unitaires fonctionnels et ne présente pas d'erreurs détectée par Ruff.

---

### TP 1B – Premier pipeline d'intégration continue

#### Étape 7 – Création du workflow CI
le premier pipeline d'intégration continue.

```bash
git switch -c ci/premier-pipeline
```

Le fichier [ci.yml](./.github/workflows/ci.yml) a été créé
dans le dossier `.github/workflows/`.

##### Configuration du workflow

```yaml
name: CI

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]

permissions:
  contents: read

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - run: pip install -r requirements-dev.txt
      - run: ruff check .
      - run: pytest --junitxml=rapport-tests.xml
```

##### Fonctionnement du pipeline

Le workflow se déclenche automatiquement lors :

- D'un push sur la branche `main`.
- D'une Pull Request à destination de la branche `main`.

Le pipeline exécute les étapes suivantes :

| Étape | Description |
|---|---|
| Checkout | Récupération du code source du dépôt. |
| Setup Python | Configuration de Python 3.12. |
| Installation des dépendances | Installation des packages nécessaires au projet. |
| Ruff | Analyse statique et vérification de la qualité du code. |
| Pytest | Exécution des tests unitaires. |
| Rapport JUnit | Génération des résultats des tests au format XML. |

##### Sécurité du workflow

Les permissions du workflow sont limitées à `contents: read`
afin de respecter le principe du moindre privilège.

Le runner GitHub Actions utilise un environnement
Ubuntu (`ubuntu-latest`).

##### Versionnement

- Branche : `ci/premier-pipeline`
- Commit : `ci: ajout du premier pipeline CI`
- Pull Request : [#6 – Premier pipeline CI](https://github.com/alissersdv/vincitasks/pull/6)
- Statut : fusionnée dans `main`.


#### Étape 8 – Observation de l'exécution

Le premier pipeline CI a été exécuté avec succès
après la fusion de la Pull Request n°6.

| Indicateur | Résultat |
|---|---|
| Statut du pipeline | Success |
| Durée totale du workflow | 12 secondes |
| Durée du job test | 9 secondes |
| Durée de pip install | À compléter |
| Déclencheur | Push sur main |
| Nombre d'avertissements | 1 |

![alt text](captures/image-3.png)



#### Étape 9 – Échec volontaire d'un test

L'objectif de cette étape est de vérifier que le pipeline
CI est capable de détecter automatiquement une erreur
dans le code.

Une branche dédiée `test/echec-pipeline` a été créée.

Le test `test_health` du fichier `tests/test_tasks.py`
a été volontairement modifié.

Avant modification :

```python
assert resp.get_json()["status"] == "ok"
```

Après modification :

```python
assert resp.get_json()["status"] == "ko"
```

##### Détection de l'erreur

Après l'exécution du pipeline GitHub Actions, Pytest
a détecté une erreur dans le test `test_health`.

Le message d'erreur obtenu est le suivant :

```text
AssertionError: assert 'ok' == 'ko'
```

| Indicateur | Résultat |
|---|---|
| Statut du pipeline | Failure |
| Nombre total de tests | 8 |
| Tests réussis | 7 |
| Tests échoués | 1 |
| Durée du job | 11 secondes |
| Durée des tests | 0,12 seconde |
| Code de sortie | 1 |

**Capture d'écran du pipeline en échec :**

![Échec volontaire du pipeline CI](captures/image-4.png)

##### Correction de l'erreur

La modification volontaire a été annulée avec la
commande `git revert`, afin de conserver l'historique
des modifications.

La Pull Request contenant le test incorrect ayant été
fusionnée avant sa correction, une branche
`fix/retour-ci-vert` a été créée pour rétablir le
bon fonctionnement du pipeline.

```bash
git revert --no-edit 8f375cc
```

La valeur attendue par le test a ainsi été rétablie
à `ok`.

Après la correction, le pipeline CI est revenu au vert.

**Capture d'écran du pipeline après correction :**

![Retour au vert du pipeline CI](captures/image-5.png)

##### Analyse du temps de détection

Le job en échec a duré 11 secondes.


Un délai de détection court est important pour l'équipe car il permet :

- D'identifier rapidement les erreurs et les régressions.
- De réduire le temps nécessaire à leur correction.
- De limiter les risques d'intégration de code défectueux.
- D'améliorer la qualité et la fiabilité du code.


---

### TP 1C – Industrialisation du pipeline

#### Étape 10 – Deux jobs et une matrice Python


Une branche dédiée `ci/industrialisation-pipeline` a été
créée afin de modifier le workflow GitHub Actions.

##### Séparation des jobs

Le fichier [.github/workflows/ci.yml](./.github/workflows/ci.yml)
a été modifié afin de mettre en place deux jobs distincts :

- `lint` : analyse statique du code avec Ruff.
- `test` : exécution des tests unitaires avec Pytest.

Le job `test` dépend du job `lint` grâce à l'instruction :

```yaml
needs: lint
```

Les tests unitaires sont ainsi exécutés uniquement
si l'analyse statique réussit.

##### Mise en place de la matrice Python

Une matrice a été configurée afin de vérifier la
compatibilité de l'application avec plusieurs versions
de Python.

```yaml
strategy:
  fail-fast: false
  matrix:
    python-version: ["3.11", "3.12"]
```

les autres exécutions de la matrice lorsqu'un test
échoue sur une version de Python.

##### Résultats du pipeline

| Job | Version Python | Statut |
|---|---|---|
| Lint (ruff) | 3.12 | Success |
| Tests (Python 3.11) | 3.11 | Success |
| Tests (Python 3.12) | 3.12 | Success |

![Exécution des jobs du pipeline CI](captures/image-6.png)

##### Archivage des rapports JUnit

Les résultats des tests sont générés au format XML
avec la commande suivante :

```bash
pytest --junitxml=rapport-tests.xml
```

L'action `actions/upload-artifact@v4` permet ensuite
d'archiver les rapports générés.

```yaml
- name: Archiver le rapport JUnit
  if: always()
  uses: actions/upload-artifact@v4
  with:
    name: rapport-tests-${{ matrix.python-version }}
    path: rapport-tests.xml
```

L'instruction `if: always()` permet de tenter
l'archivage du rapport même en cas d'échec des tests.

##### Rapports JUnit disponibles

| Artefact | Taille | Téléchargement |
|---|---|---|
| rapport-tests-3.11 | 433 octets | [Télécharger le rapport Python 3.11](https://github.com/alissersdv/vincitasks/actions/runs/46443779820/artifacts/15391840519) |
| rapport-tests-3.12 | 433 octets | [Télécharger le rapport Python 3.12](https://github.com/alissersdv/vincitasks/actions/runs/46443779820/artifacts/15390362680) |

Les artefacts sont également disponibles depuis
la page d'exécution du workflow :

[Consulter l'exécution GitHub Actions](https://github.com/alissersdv/vincitasks/actions/runs/46443779820)

Chaque artefact dispose d'une empreinte SHA-256
permettant de vérifier son intégrité.

##### Versionnement

- Branche : `ci/industrialisation-pipeline`
- Pull Request : [#10](https://github.com/alissersdv/vincitasks/pull/10)
- Statut : fusionnée avec succès dans `main`.


#### Étape 11 – Mise en cache des dépendances

L'objectif de cette étape est d'optimiser les performances
du pipeline CI en mettant en cache les dépendances Python.

Une branche dédiée `ci/cache-pip` a été créée.

##### Configuration du cache

Le fichier `.github/workflows/ci.yml` a été modifié
afin d'activer le cache pip dans les jobs lint et test.

```yaml
- uses: actions/setup-python@v5
  with:
    python-version: ${{ matrix.python-version }}
    cache: pip
    cache-dependency-path: requirements-dev.txt
```

Le paramètre `cache: pip` permet de conserver les
packages téléchargés lors des précédentes exécutions.

Le paramètre `cache-dependency-path` permet de calculer
la clé du cache à partir du fichier de dépendances.

##### Résultats des jobs

| Job | Durée | Statut |
|---|---|---|
| Lint (ruff) | 12 secondes | Success |
| Tests (Python 3.11) | 13 secondes | Success |
| Tests (Python 3.12) | 11 secondes | Success |

![Exécution du pipeline avec le cache pip](captures/image-7.png)
##### Résultats des jobs

| Job | Sans cache (CI #10) | Premier passage (CI #11) | Second passage (CI #12) | Statut |
|---|---:|---:|---:|---|
| Lint (ruff) | 12 s | 14 s | 12 s | Success |
| Tests (Python 3.11) | 13 s | 15 s | 14 s | Success |
| Tests (Python 3.12) | 11 s | 11 s | 12 s | Success |

![Exécution du pipeline avec le cache pip](captures/image-7.png)

##### Comparaison des durées globales

| Exécution | Durée totale |
|---|---:|
| Sans cache - CI #10 | 30 secondes |
| Premier passage avec cache activé - CI #11 | 34 secondes |
| Deuxième passage après fusion - CI #12 | 32 secondes |

Une réduction de 2 secondes, soit environ 5,88 %,
a été observée entre le premier et le deuxième passage
avec le cache activé.

Cependant, l'exécution sans cache reste la plus rapide,
avec une durée totale de 30 secondes.

![Comparaison des exécutions du pipeline](captures/image-8.png)

##### Comparaison des durées d'installation des dépendances

| Job | Sans cache (CI #10) | Premier passage (CI #11) | Second passage (CI #12) |
|---|---:|---:|---:|
| Lint (ruff) | 4 s | 4 s | 5 s |
| Tests Python 3.11 | 4 s | 3 s | 5 s |
| Tests Python 3.12 | 3 s | 3 s | 3 s |
| **Durée totale du workflow** | **30 s** | **34 s** | **32 s** |

##### Analyse des résultats

Le cache pip permet de limiter les téléchargements
répétés des dépendances Python.

La commande `pip install` reste nécessaire, car le cache
conserve les packages téléchargés et non l'environnement
Python entièrement installé.

Les mesures réalisées montrent que :

- Le job Lint passe de 4 à 5 secondes.
- Le job Python 3.11 passe de 4 à 3 secondes lors du
  premier passage, puis à 5 secondes lors du second.
- Le job Python 3.12 reste stable à 3 secondes.

Aucun gain de performance significatif n'a été constaté
concernant l'installation des dépendances.

Plusieurs facteurs peuvent expliquer ces résultats :

- Le faible nombre de dépendances du projet VinciTasks.
- Le temps nécessaire à la restauration et à
  l'enregistrement du cache.
- Les variations de performances des runners GitHub.
- Les variations du débit réseau.
- La différence de contexte entre une Pull Request
  et une exécution sur la branche main.

La restauration effective du cache doit également être
confirmée dans les logs de l'action setup-python.

##### Conclusion

L'activation du cache pip constitue une optimisation
potentiellement intéressante pour des projets plus
volumineux comportant davantage de dépendances.

Cependant, dans le cadre du projet VinciTasks, les
mesures réalisées ne démontrent pas de réduction
significative du temps d'installation.

Le cache reste configuré afin de préparer le pipeline
à une éventuelle augmentation du nombre de dépendances.

##### Versionnement

- Branche : `ci/cache-pip`
- Commit : `ci: activation du cache pip`
- Pull Request : [#11](https://github.com/alissersdv/vincitasks/pull/11)
- Statut : fusionnée avec succès dans main.

#### Étape 12 – Rendre le pipeline obligatoire

L'objectif de cette étape est d'empêcher la fusion
d'une Pull Request lorsque les vérifications du
pipeline CI échouent.

##### Configuration du Ruleset

Le Ruleset `Protection-main` a été modifié afin
d'intégrer les vérifications obligatoires.

Les options suivantes ont été activées :

| Règle | Justification |
|---|---|
| Require status checks to pass | Empêcher la fusion lorsque les vérifications obligatoires échouent. |
| Require branches to be up to date before merging | Garantir que les modifications sont testées avec la dernière version de main. |

Les trois checks suivants ont été rendus obligatoires :

- Lint (ruff)
- Tests (Python 3.11)
- Tests (Python 3.12)

![Configuration des checks obligatoires](captures/image-10.png)

##### Vérification du fonctionnement

Une branche dédiée a été créée afin de vérifier
le fonctionnement des nouvelles règles.

```bash
git switch -c test/verification-checks
```

Le test `test_health` a été volontairement modifié
afin de provoquer un échec du pipeline.

```python
assert resp.get_json()["status"] == "ko"
```

Une Pull Request a ensuite été créée à destination
de la branche `main`.

##### Résultats avant correction

| Job | Durée | Statut |
|---|---:|---|
| Lint (ruff) | 12 s | Success |
| Tests (Python 3.11) | 17 s | Failure |
| Tests (Python 3.12) | 16 s | Failure |

GitHub Actions a détecté deux checks en échec.

![Échec des checks obligatoires](captures/image-9.png)

La réussite des trois checks étant obligatoire,
la fusion ne peut pas être autorisée tant que
les tests restent en échec.

##### Correction du test

La modification volontaire a été annulée avec
la commande suivante :

```bash
git revert --no-edit HEAD
git push
```

Une nouvelle exécution du pipeline a automatiquement
été déclenchée.

##### Résultats après correction

| Job | Durée | Statut |
|---|---:|---|
| Lint (ruff) | 12 s | Success |
| Tests (Python 3.11) | 19 s | Success |
| Tests (Python 3.12) | 13 s | Success |
| **Durée totale du workflow** | **37 s** | **Success** |

Les trois checks obligatoires sont désormais réussis.

Deux artefacts JUnit ont également été générés.

![Retour au vert du pipeline CI](captures/image-11.png)

##### Versionnement

- Branche : `test/verification-checks`
- Pull Request : [#12](https://github.com/alissersdv/vincitasks/pull/12)
- Exécution de correction : CI #14
- Statut du pipeline : Success

##### Conclusion

Contrairement à l'étape 9, la réussite du pipeline CI
est désormais une condition obligatoire pour intégrer
des modifications dans la branche principale.

Cette configuration constitue une barrière de qualité
(Quality Gate) permettant de limiter les risques
d'intégration de code défectueux dans main.
#### Étape 13 – Badge CI et gestion de la concurrence

L'objectif de cette dernière étape est d'améliorer la
visibilité du statut du pipeline CI et d'optimiser
l'utilisation des ressources GitHub Actions.

Une branche dédiée `ci/badge-concurrency` a été créée.

##### Ajout du badge CI

Le fichier `README.md` a été modifié afin d'afficher
automatiquement le statut du pipeline CI de la branche
principale.

```markdown
![CI](https://github.com/alissersdv/vincitasks/actions/workflows/ci.yml/badge.svg?branch=main)
```

Le badge affiche le statut `passing` lorsque le pipeline
s'exécute avec succès et `failing` en cas d'échec.

La présence du badge a été vérifiée sur la branche `main`.

![Badge CI passing dans le README](captures/image-12.png)

##### Gestion des exécutions concurrentes

Le bloc suivant a été ajouté dans le fichier
`.github/workflows/ci.yml` :

```yaml
concurrency:
  group: ci-${{ github.ref }}
  cancel-in-progress: true
```

| Paramètre | Description |
|---|---|
| `concurrency` | Gestion des exécutions concurrentes du workflow. |
| `group` | Définition du groupe de concurrence. |
| `github.ref` | Référence Git associée à l'exécution. |
| `cancel-in-progress` | Annulation des anciennes exécutions encore en cours dans le même groupe. |

Cette configuration permet d'éviter l'exécution de
pipelines devenus obsolètes lorsqu'un nouveau commit
est poussé sur la même référence Git.

Elle permet également de limiter la consommation des
ressources des runners GitHub Actions.

##### Validation finale du pipeline

| Job | Durée | Statut |
|---|---:|---|
| Lint (ruff) | 12 s | Success |
| Tests (Python 3.11) | 11 s | Success |
| Tests (Python 3.12) | 12 s | Success |

Les trois checks obligatoires se sont exécutés avec
succès et le badge CI affiche le statut `passing`.

Le mécanisme d'annulation automatique est configuré,
mais son déclenchement effectif n'a pas été documenté
par une capture spécifique.

##### Versionnement

- Branche : `ci/badge-concurrency`
- Commit : `ci: ajout du badge CI et gestion de la concurrence`
- Statut : intégré dans la branche `main`.

---

## Bonus 1 – Mise en place d'un pipeline GitLab CI/CD

### Objectif

L'objectif de ce bonus est de reproduire le pipeline
GitHub Actions sur GitLab CI/CD et de comparer les
fonctionnalités ainsi que les syntaxes des deux plateformes.

### Nettoyage du dépôt

Avant l'importation du projet sur GitLab, un nettoyage
du dépôt GitHub a été réalisé.

Une branche `chore/nettoyage-depot` a été créée afin de :

- Compléter le fichier `.gitignore`.
- Retirer l'environnement virtuel `.venv` du suivi Git.
- Retirer les fichiers compilés Python.
- Exclure les dossiers de cache.
- Conserver uniquement les fichiers nécessaires au projet.

La Pull Request de nettoyage a été fusionnée avec
succès après la validation des trois checks obligatoires.

Commit de fusion : `6137e95`.

### Importation du projet sur GitLab

Le dépôt VinciTasks a été importé depuis GitHub
vers GitLab.

- [Dépôt GitHub](https://github.com/alissersdv/vincitasks)
- [Dépôt GitLab](https://gitlab.com/abdallahlissersdv/vincitasks)

Un deuxième dépôt distant a été configuré afin de
conserver les deux plateformes indépendantes.

```bash
git remote add gitlab git@gitlab.com:abdallahlissersdv/vincitasks.git
```

La connexion SSH a été vérifiée avec la commande :

```bash
ssh -T git@gitlab.com
```

Résultat :

```text
Welcome to GitLab, @abdallahlissersdv!
```

### Création du pipeline GitLab CI/CD

Une branche dédiée a été créée :

```bash
git switch -c ci/gitlab-pipeline gitlab/main
```

Le fichier `.gitlab-ci.yml` a été créé à la racine
du dépôt.

[Consulter le fichier .gitlab-ci.yml](https://gitlab.com/abdallahlissersdv/vincitasks/-/blob/ci/gitlab-pipeline/.gitlab-ci.yml)

Le pipeline reprend les fonctionnalités précédemment
mises en place avec GitHub Actions :

- Analyse statique avec Ruff.
- Tests unitaires avec Pytest.
- Matrice Python 3.11 et 3.12.
- Dépendances entre les jobs.
- Mise en cache des dépendances pip.
- Archivage des rapports JUnit.
- Annulation automatique des exécutions obsolètes.

### Configuration du pipeline

```yaml
workflow:
  auto_cancel:
    on_new_commit: interruptible
  rules:
    - if: '$CI_PIPELINE_SOURCE == "merge_request_event"'
    - if: '$CI_COMMIT_BRANCH == "main" && $CI_PIPELINE_SOURCE == "push"'

stages:
  - lint
  - test

variables:
  PIP_CACHE_DIR: "$CI_PROJECT_DIR/.cache/pip"

default:
  interruptible: true

  cache:
    key:
      files:
        - requirements.txt
        - requirements-dev.txt
      prefix: "pip-${PYTHON_VERSION}"
    paths:
      - .cache/pip/

  before_script:
    - pip install -r requirements-dev.txt

lint:
  stage: lint
  image: python:3.12

  variables:
    PYTHON_VERSION: "3.12"

  script:
    - ruff check .

test:
  stage: test
  image: python:${PYTHON_VERSION}

  needs:
    - lint

  parallel:
    matrix:
      - PYTHON_VERSION: ["3.11", "3.12"]

  script:
    - pytest --junitxml=rapport-tests.xml

  artifacts:
    name: "rapport-tests-${PYTHON_VERSION}"
    when: always
    paths:
      - rapport-tests.xml
    reports:
      junit: rapport-tests.xml
```

### Résultat de l'exécution

| Indicateur | Résultat |
|---|---|
| Pipeline | #3133613713 |
| Commit | 147153b |
| Stage lint | Success |
| Stage test | Success |
| Durée totale | 1 min 24 s |
| Statut global | Réussi |

[Consulter le pipeline GitLab](https://gitlab.com/abdallahlissersdv/vincitasks/-/pipelines/3133613713)

![alt text](captures/gitlab.png)

### Comparaison des syntaxes GitHub Actions et GitLab CI

| Fonctionnalité | GitHub Actions | GitLab CI/CD |
|---|---|---|
| Fichier de configuration | `.github/workflows/ci.yml` | `.gitlab-ci.yml` |
| Déclenchement | `on` | `workflow: rules` |
| Organisation | `jobs` | `stages` et jobs |
| Environnement d'exécution | `runs-on` | `image` |
| Installation de Python | `actions/setup-python` | Image Docker Python |
| Commandes | `run` | `script` |
| Commandes communes | Étapes dans chaque job | `before_script` |
| Dépendances entre jobs | `needs` | `needs` |
| Matrice | `strategy.matrix` | `parallel.matrix` |
| Cache | `cache: pip` | `cache: paths` |
| Archivage | `actions/upload-artifact` | `artifacts` |
| Rapport JUnit | Fichier XML archivé | `artifacts.reports.junit` |
| Annulation automatique | `concurrency` | `interruptible` et `auto_cancel` |
| Demande de fusion | Pull Request | Merge Request |

### Comparaison des performances

| Plateforme | Durée du pipeline | Résultat |
|---|---:|---|
| GitHub Actions (CI #12) | 32 s | Success |
| GitLab CI/CD | 84 s | Success |

Dans les exécutions observées, GitHub Actions présente
une durée globale inférieure à celle de GitLab CI/CD.

Cette différence peut notamment s'expliquer par :

- Le téléchargement et la préparation des images Docker.
- La configuration des runners.
- La restauration des caches.
- Les différences entre les environnements d'exécution.
- Les variations de performances et de débit réseau.

Ces mesures isolées ne permettent pas de conclure
qu'une plateforme est systématiquement plus rapide
que l'autre.

### Versionnement

- Branche : `ci/gitlab-pipeline`
- Commit : `147153b`
- Message : `ci: ajout du pipeline GitLab CI`
- Merge Request : [#16](https://gitlab.com/abdallahlissersdv/vincitasks/-/merge_requests/16)






## Jour 2 – Build, versionnement et déploiement continu

### TP 2A – Construire et publier l'image

#### Étape 1 – Écrire le Dockerfile

##### Objectif

L'objectif de cette étape est de conteneuriser l'application
VinciTasks en utilisant une image Docker optimisée et sécurisée.

Une branche dédiée `feat/conteneurisation` a été créée.

##### Environnement technique

| Composant | Version |
|---|---|
| Système d'exploitation | Linux Mint |
| Docker Engine | 29.10.1 |
| Docker Compose | 5.8.1 |
| Python dans le conteneur | 3.12 |
| Gunicorn | 22.0.0 |

##### Configuration du Dockerfile

Un Dockerfile multi-stage a été créé à la racine du projet.

La première étape, nommée `build`, permet d'installer les
dépendances Python dans le répertoire `/install`.

La seconde étape, nommée `runtime`, récupère uniquement
les dépendances installées et le code source nécessaire
à l'exécution de l'application.

![Configuration du Dockerfile multi-stage](captures/jour2/image.png)

##### Justification des choix techniques

| Configuration | Justification |
|---|---|
| `python:3.12-slim` | Réduire la taille de l'image Docker. |
| Multi-stage build | Séparer la construction de l'exécution. |
| `pip install --no-cache-dir` | Éviter de conserver le cache pip dans l'image. |
| `COPY --from=build` | Récupérer uniquement les dépendances installées. |
| `USER 10001:10001` | Exécuter l'application sans privilèges root. |
| `APP_VERSION` | Identifier la version de l'application déployée. |
| `VINCITASKS_DB=/tmp/vincitasks.db` | Permettre l'écriture de la base SQLite par l'utilisateur non root. |
| `EXPOSE 8000` | Documenter le port utilisé par l'application. |
| `HEALTHCHECK` | Vérifier automatiquement la disponibilité de l'application. |
| Gunicorn | Utiliser un serveur WSGI adapté à un environnement de production. |

Le fichier `requirements.txt` est copié avant le code
source afin de favoriser la réutilisation du cache des
couches Docker lorsque les dépendances ne changent pas.

Le contrôle de santé utilise le module `urllib.request`
de Python afin d'éviter l'installation d'un outil
supplémentaire comme curl dans l'image finale.

##### Configuration du fichier .dockerignore

Un fichier `.dockerignore` a également été créé afin
d'exclure les fichiers inutiles du contexte de construction.

Les principales exclusions sont :

- Le répertoire `.git`.
- L'environnement virtuel `.venv`.
- Les tests unitaires.
- Les bases de données SQLite.
- Les fichiers de cache Python.
- Les variables d'environnement locales.
- Les captures d'écran et les documents.
- Les dépendances de développement.

Cette configuration réduit la quantité de fichiers
transmis lors de la construction et limite les risques
d'intégration de fichiers inutiles ou sensibles.

---

#### Étape 2 – Tester l'image Docker en local

##### Construction de l'image

L'image Docker a été construite avec la commande suivante :

```bash
docker build --build-arg APP_VERSION=0.0.1-local \
  -t vincitasks:local .
```

L'argument `APP_VERSION` permet de transmettre la version
de l'application lors de la construction de l'image.

![Construction de l'image Docker](captures/jour2/image-2.png)

##### Démarrage du conteneur

Le conteneur a été démarré avec la commande suivante :

```bash
docker run -d --name vt -p 8000:8000 vincitasks:local
```

Le port 8000 du conteneur est associé au port 8000
de la machine hôte.

##### Vérification du fonctionnement

Les commandes suivantes permettent de vérifier
le fonctionnement de l'application :

```bash
docker ps
curl http://localhost:8000/health
docker exec vt id
```

Résultat attendu pour la route `/health` :

```json
{"status":"ok","version":"0.0.1-local"}
```

L'identifiant de l'utilisateur doit correspondre
à l'UID 10001 afin de confirmer que l'application
ne s'exécute pas avec les privilèges root.

![Vérification de l'application et de l'utilisateur](captures/jour2/image-3.png)

##### Vérification du HEALTHCHECK

Le statut de santé du conteneur est vérifié avec :

```bash
docker inspect --format '{{.State.Health.Status}}' vt
```

Les variables d'environnement sont également vérifiées :

```bash
docker exec vt printenv APP_VERSION VINCITASKS_DB
```

| Indicateur | Résultat attendu |
|---|---|
| État de santé | healthy |
| APP_VERSION | 0.0.1-local |
| VINCITASKS_DB | /tmp/vincitasks.db |
| UID | 10001 |

![Vérification du healthcheck et des variables](captures/jour2/image-4.png)

##### Résultats de la comparaison

| Indicateur | Image complète | Image Slim |
|---|---:|---:|
| Image Docker | vincitasks:full | vincitasks:local |
| Image de base | python:3.12 | python:3.12-slim |
| Identifiant | 0b61014ef35c | 0db02011d84e |
| Disk Usage | 1,62 Go | 196 Mo |
| Content Size | 416 Mo | 47,3 Mo |

![Comparaison des tailles des images Docker](captures/jour2/image-5.png)

##### Calcul de la réduction de taille

Formule utilisée :

Réduction (%) = ((Taille initiale - Taille finale)
                 / Taille initiale) × 100

**Occupation disque :**

- Taille initiale : 1 620 Mo.
- Taille finale : 196 Mo.
- Différence : 1 424 Mo.
- Réduction : 87,90 %.

**Taille du contenu :**

- Taille initiale : 416 Mo.
- Taille finale : 47,3 Mo.
- Différence : 368,7 Mo.
- Réduction : 88,63 %.

Les pourcentages sont calculés à partir des valeurs
arrondies affichées par Docker.

##### Analyse des résultats

L'utilisation de l'image python:3.12-slim permet
de réduire significativement la taille de l'image
Docker de VinciTasks.

L'occupation disque est environ 8,27 fois inférieure
à celle de l'image Python complète.

La taille du contenu est environ 8,79 fois inférieure.

Cette optimisation présente plusieurs avantages :

- Réduction de l'espace de stockage nécessaire.
- Réduction potentielle du temps de transfert.
- Réduction potentielle du temps de déploiement.
- Réduction du nombre de composants système.
- Limitation de la surface d'attaque potentielle.
- Optimisation du stockage dans GitHub Container Registry.

L'utilisation d'une image Slim ne garantit cependant
pas l'absence de vulnérabilités.

---

#### Étape 3 – Publier l'image depuis le pipeline


##### Configuration du workflow CD

Le pipeline CD est déclenché dans deux situations :

- Lors d'un push sur la branche principale `main`.
- Lors de la publication d'un tag Git au format `v*.*.*`.

```yaml
name: CD

on:
  push:
    branches:
      - main
    tags:
      - 'v*.*.*'

jobs:
  image:
    name: Build and publish Docker image
    runs-on: ubuntu-latest

    permissions:
      contents: read
      packages: write

    steps:
      - name: Checkout du dépôt
        uses: actions/checkout@v4

      - name: Configuration de Docker Buildx
        uses: docker/setup-buildx-action@v3

      - name: Connexion à GHCR
        uses: docker/login-action@v3
        with:
          registry: ghcr.io
          username: ${{ github.actor }}
          password: ${{ secrets.GITHUB_TOKEN }}

      - name: Génération des métadonnées Docker
        id: meta
        uses: docker/metadata-action@v5
        with:
          images: ghcr.io/${{ github.repository }}
          tags: |
            type=sha
            type=semver,pattern={{version}}

      - name: Construction et publication de l'image
        id: build
        uses: docker/build-push-action@v6
        with:
          context: .
          push: true
          tags: ${{ steps.meta.outputs.tags }}
          labels: ${{ steps.meta.outputs.labels }}
          build-args: |
            APP_VERSION=${{ steps.meta.outputs.version }}
          cache-from: type=gha
          cache-to: type=gha,mode=max
```

##### Explication des actions utilisées

| Action | Rôle |
|---|---|
| `actions/checkout@v4` | Récupérer le code source du dépôt. |
| `docker/setup-buildx-action@v3` | Configurer Docker Buildx. |
| `docker/login-action@v3` | Authentifier le runner auprès de GHCR. |
| `docker/metadata-action@v5` | Générer les tags et les labels Docker. |
| `docker/build-push-action@v6` | Construire et publier l'image Docker. |

##### Gestion des permissions

Le principe du moindre privilège est appliqué au job
de construction et de publication de l'image.

| Permission | Justification |
|---|---|
| `contents: read` | Autoriser la lecture du dépôt GitHub. |
| `packages: write` | Autoriser la publication de l'image dans GHCR. |

Aucun token personnel n'est ajouté en clair dans
le fichier de configuration.

##### Génération automatique des tags

L'action `docker/metadata-action` permet de générer
automatiquement les tags de l'image Docker.

| Configuration | Objectif |
|---|---|
| `type=sha` | Identifier l'image à partir du commit Git. |
| `type=semver` | Identifier une version selon le versionnement sémantique. |
| `APP_VERSION` | Transmettre la version à l'application. |

##### Gestion du cache Docker

Le cache de construction est configuré avec les
paramètres suivants :

```yaml
cache-from: type=gha
cache-to: type=gha,mode=max
```

Cette configuration permet de réutiliser les couches
Docker construites lors des précédentes exécutions.

L'objectif est de réduire les opérations de construction
redondantes et d'optimiser les performances du pipeline.

##### Validation de la Pull Request

La Pull Request #23 a été créée depuis la branche
`feat/conteneurisation` vers la branche `main`.

Avant la fusion, les trois vérifications obligatoires
du pipeline CI ont été exécutées.

| Job | Durée | Statut |
|---|---:|---|
| Lint (ruff) | 19 s | Success |
| Tests (Python 3.11) | 9 s | Success |
| Tests (Python 3.12) | 9 s | Success |
| Durée totale du pipeline | 34 s | Success |

Deux artefacts JUnit ont été générés.

Les trois vérifications obligatoires ont réussi,
permettant la fusion de la Pull Request.

Trois avertissements non bloquants ont été signalés.

##### Première exécution du pipeline CD

Après la fusion de la Pull Request #23 dans `main`,
le pipeline CD a été automatiquement déclenché.

| Indicateur | Résultat |
|---|---|
| Workflow | CD #1 |
| Événement déclencheur | Push sur main |
| Commit de fusion | 0d59325 |
| Durée totale | 39 secondes |
| Durée du job | 36 secondes |
| Durée du build Docker | 15 secondes |
| Cache utilisé | 0 % |
| Nombre d'artefacts | 1 |
| Taille de l'artefact Docker Build | 56,44 Ko |
| Statut | Success |

Le taux de cache de 0 % correspond à la première
exécution observée du pipeline de construction Docker.

Les prochaines exécutions pourront potentiellement
réutiliser les couches précédemment mises en cache.


##### Vérification de la publication dans GHCR

L'image Docker a été publiée avec le tag suivant :

```text
ghcr.io/alissersdv/vincitasks:sha-0d59325
```

| Indicateur | Résultat |
|---|---|
| Registre | ghcr.io |
| Package | vincitasks |
| Tag | sha-0d59325 |
| Visibilité | Public |
| Publication | Réussie |

Le package étant public, son téléchargement ne nécessite
pas d'authentification auprès du registre.

L'image peut être téléchargée avec la commande suivante :

```bash
docker pull ghcr.io/alissersdv/vincitasks:sha-0d59325
```

[Consulter le package VinciTasks](https://github.com/alissersdv/vincitasks/pkgs/container/vincitasks)

##### Versionnement

- Branche : `feat/conteneurisation`.
- Pull Request : [#23](https://github.com/alissersdv/vincitasks/pull/23).
- Commit de fusion : `0d59325`.
- Workflow : `.github/workflows/cd.yml`.
- Statut : fusionnée avec succès dans `main`.


---

#### Étape 4 – Première version livrable

##### Objectif

L'objectif de cette étape est de publier la première
version officielle de l'image Docker de VinciTasks
en utilisant le versionnement sémantique.

##### Création du tag Git

La référence de la branche distante `origin/main`
a été actualisée :

```bash
git fetch origin
```

Un tag Git annoté a ensuite été créé :

```bash
git tag -a v1.0.0 origin/main \
  -m "Première version livrable"
```

Le tag a été publié sur GitHub :

```bash
git push origin v1.0.0
```

Résultat obtenu :

```text
[new tag] v1.0.0 -> v1.0.0
```

Le tag a été créé directement depuis `origin/main`
afin de ne pas inclure les modifications locales
du rapport et des captures d'écran.

##### Publication de l'image versionnée

La publication du tag Git déclenche automatiquement
le workflow CD configuré précédemment.

L'image Docker versionnée suivante est désormais
disponible dans GitHub Container Registry :

```text
ghcr.io/alissersdv/vincitasks:1.0.0
```

##### Inspection de l'image Docker

Le manifeste de l'image Docker distante a été inspecté
avec la commande suivante :

```bash
docker buildx imagetools inspect \
  ghcr.io/alissersdv/vincitasks:1.0.0
```

Résultats obtenus :

| Indicateur | Résultat |
|---|---|
| Tag Git | v1.0.0 |
| Tag Docker | 1.0.0 |
| Registre | ghcr.io |
| Package | vincitasks |
| Architecture | linux/amd64 |
| Type | OCI Image Index |
| Publication | Réussie |

##### Récupération du digest SHA256

Le digest SHA256 de l'index OCI de la version 1.0.0
a été récupéré à partir du résultat de la commande
d'inspection.

```text
sha256:8d05066ca2f77b0fa5da61c128cfbc10c0968590dabf01bdac233b0d7bbee347
```

La référence immuable de l'image est donc :

```text
ghcr.io/alissersdv/vincitasks@sha256:8d05066ca2f77b0fa5da61c128cfbc10c0968590dabf01bdac233b0d7bbee347
```

Cette référence pourra être utilisée lors des
prochaines étapes de déploiement continu.

##### Différence entre un tag et un digest

Un tag est un identifiant lisible permettant de
désigner une version d'une image Docker, mais il
peut être réaffecté à une autre image.

Un digest est un identifiant cryptographique immuable
associé au contenu d'une image ou de son manifeste,
permettant de récupérer exactement le contenu identifié.




##### Captures d'écran – Étapes 3 et 4

Les captures suivantes documentent la réalisation
des étapes de construction, de publication et
de versionnement de l'image Docker.

![alt text](captures/jour2/image-6.png)

![alt text](captures/jour2/image-7.png)

![alt text](captures/jour2/image-8.png)

![alt text](captures/jour2/image-9.png)

##### Versionnement

- Tag Git : `v1.0.0`.
- Tag Docker : `1.0.0`.
- Registre : GitHub Container Registry.
- Statut : image publiée avec succès.

##### Conclusion

La première version Docker de VinciTasks a été
publiée avec succès dans GitHub Container Registry.

L'utilisation d'un digest SHA256 permet de garantir
l'identification exacte de l'image lors des futurs
déploiements.




![Listes environnements](captures/jour2/image-10.png)
![recette](captures/jour2/image-11.png)

![production](captures/jour2/image-12.png)





![scripts + tests](captures/jour2/image-13.png)
## Jour 3 – Sécurité dans le pipeline (secrets, SAST, SCA)

## Jour 4 – DAST, non-régression, performance du pipeline
