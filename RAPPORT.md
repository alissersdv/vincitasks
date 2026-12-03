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

---

### TP 2B – Déploiement continu en recette et en production

#### Étape 5 – Créer les environnements

##### Objectif

L'objectif de cette étape est de mettre en place deux
environnements de déploiement dans GitHub Actions :

- Recette : environnement de validation automatique.
- Production : environnement protégé nécessitant
  une approbation humaine avant le déploiement.

Cette séparation permet de contrôler le passage
d'une version en production après sa validation
dans l'environnement de recette.

##### Création des environnements

Les deux environnements ont été créés depuis :

Settings > Environments > New environment

![Listes environnements](captures/jour2/image-10.png)

##### Configuration de l'environnement recette

L'environnement `recette` est configuré pour permettre
un déploiement automatique sans intervention humaine.

| Paramètre | Configuration |
|---|---|
| Nom | recette |
| Required reviewers | Désactivé |
| Wait timer | Désactivé |
| Branche autorisée | main |
| Tags autorisés | v* |
| Contournement administrateur | Autorisé |

![recette](captures/jour2/image-11.png)

Cette configuration permet de tester automatiquement
les images Docker provenant de la branche principale
ou d'un tag de version.

##### Configuration de l'environnement production

L'environnement `production` dispose de règles de
protection supplémentaires.

| Paramètre | Configuration |
|---|---|
| Nom | production |
| Required reviewers | Activé |
| Approbateur 1 | valentinsdv |
| Approbateur 2 | nesschtn |
| Prevent self-review | Activé |
| Wait timer | Désactivé |
| Branche autorisée | main |
| Tags autorisés | v* |
| Contournement administrateur | Interdit |

![production](captures/jour2/image-12.png)

L'option `Prevent self-review` empêche la personne
ayant déclenché le workflow d'approuver elle-même
son déploiement.

L'approbation d'un seul des approbateurs autorisés
est nécessaire pour poursuivre le déploiement.

Le contournement des règles de protection par les
administrateurs a également été désactivé afin de
renforcer le contrôle des mises en production.

##### Comparaison des environnements

| Critère | Recette | Production |
|---|---|---|
| Déploiement automatique | Oui | Après approbation |
| Validation humaine | Non | Obligatoire |
| Auto-approbation | Non applicable | Interdite |
| Branche autorisée | main | main |
| Tags autorisés | v* | v* |

##### Conclusion

La configuration des environnements permet de séparer
la validation technique de la décision de mise en
production.

Ce mécanisme constitue une barrière supplémentaire
avant le déploiement d'une nouvelle version.

---

#### Étape 6 – Créer les jobs de déploiement

##### Objectif

L'objectif de cette étape est de compléter le pipeline
CD afin d'automatiser le déploiement de VinciTasks
en recette puis en production.

Les deux environnements doivent utiliser exactement
la même image Docker, identifiée par son digest SHA256.

Dans le cadre de ce TP, les déploiements sont simulés
directement sur les runners GitHub Actions.

Aucun serveur de production permanent n'est utilisé.

##### Création du fichier .gitattributes

Un fichier `.gitattributes` a été créé à la racine
du dépôt avec le contenu suivant :

```gitattributes
*.sh text eol=lf
```

Cette configuration impose l'utilisation des fins
de ligne LF pour les scripts Shell.

Elle permet d'éviter les problèmes de compatibilité
entre les environnements Windows et Linux.

##### Création du script de déploiement

Le fichier `scripts/deploy.sh` a été créé.

```bash
#!/usr/bin/env bash
set -euo pipefail

ENV_NAME="$1"; IMAGE="$2"

echo "Déploiement de ${IMAGE} sur ${ENV_NAME}"

docker rm -f "vincitasks-${ENV_NAME}" \
  >/dev/null 2>&1 || true

docker run -d --name "vincitasks-${ENV_NAME}" \
  -p 8000:8000 "${IMAGE}"
```

Le script reçoit deux arguments :

- Le nom de l'environnement cible.
- La référence de l'image Docker à déployer.

| Instruction | Rôle |
|---|---|
| set -e | Arrêter le script lorsqu'une commande échoue. |
| set -u | Détecter les variables non définies. |
| pipefail | Détecter les erreurs dans les pipelines Bash. |
| docker rm -f | Supprimer l'ancien conteneur s'il existe. |
| docker run -d | Démarrer le nouveau conteneur en arrière-plan. |
| -p 8000:8000 | Publier le port de l'application. |

Ce script peut être utilisé pour les deux
environnements de déploiement.

##### Création du script de smoke test

Le fichier `scripts/smoke-test.sh` a été créé.

```bash
#!/usr/bin/env bash
set -euo pipefail

EXPECTED="$1"

for i in $(seq 1 20); do
  if BODY=$(curl -fsS http://localhost:8000/health); then
    echo "$BODY" | grep -q "\"version\":\"${EXPECTED}\"" && exit 0
    echo "Version inattendue : $BODY"; exit 1
  fi
  sleep 2
done

echo "L'application ne répond pas"; exit 1
```

Le script effectue jusqu'à 20 tentatives de connexion
à la route `/health`, avec une attente de deux secondes
entre les tentatives infructueuses.

Il vérifie également que la version retournée par
l'application correspond à la version attendue.

| Situation | Code de retour |
|---|---|
| Application disponible et version correcte | 0 |
| Application disponible mais version incorrecte | 1 |
| Application indisponible après les tentatives | 1 |

##### Validation de la syntaxe des scripts

La syntaxe des deux scripts a été vérifiée avec
les commandes suivantes :

```bash
bash -n scripts/deploy.sh
bash -n scripts/smoke-test.sh
```

Aucune erreur de syntaxe n'a été affichée.

##### Test local du déploiement

Le script de déploiement a été testé en utilisant
l'image Docker construite lors de l'étape 2.

```bash
bash scripts/deploy.sh recette vincitasks:local
```

Le conteneur `vincitasks-recette` a été démarré
avec succès.

##### Test positif du smoke test

Le smoke test a été exécuté avec la version correcte.

```bash
bash scripts/smoke-test.sh 0.0.1-local
echo "Code de retour : $?"
```

Résultat obtenu :

```text
Code de retour : 0
```

Une erreur temporaire de connexion curl a été observée
lors du démarrage du conteneur.

Le mécanisme de tentatives successives a permis de
poursuivre les vérifications jusqu'à ce que
l'application soit disponible.

Le code de retour 0 confirme la réussite du smoke test.

![alt text](captures/jour2/smoke-test.png)

##### Test négatif du smoke test

Un deuxième test a été réalisé volontairement
avec une version incorrecte.

```bash
bash scripts/smoke-test.sh 9.9.9
echo "Code de retour : $?"
```

Résultat obtenu :

```text
Version inattendue : {"status":"ok","version":"0.0.1-local"}
Code de retour : 1
```

Ce résultat confirme que le script détecte une
différence entre la version attendue et la version
réellement déployée.

![scripts + tests](captures/jour2/image-13.png)

##### Vérification du healthcheck Docker

L'état de santé du conteneur a été vérifié avec :

```bash
docker inspect --format '{{.State.Health.Status}}' \
  vincitasks-recette

curl http://localhost:8000/health
```

Résultat obtenu :

```text
healthy
{"status":"ok","version":"0.0.1-local"}
```

| Vérification | Résultat | Statut |
|---|---|---|
| Démarrage du conteneur | Réussi | Success |
| Smoke test positif | Code 0 | Success |
| Smoke test négatif | Code 1 attendu | Success |
| Healthcheck Docker | healthy | Success |
| Statut de l'application | ok | Success |
| Version retournée | 0.0.1-local | Success |

Le conteneur a ensuite été supprimé :

```bash
docker rm -f vincitasks-recette
```

![résultats local docker avec health](captures/jour2/image-14.png)

##### Modification du workflow CD

Le fichier `.github/workflows/cd.yml` a été complété
afin d'ajouter deux jobs de déploiement :

- `deploy-recette`
- `deploy-production`

Le job `image` expose désormais deux sorties :

```yaml
outputs:
  version: ${{ steps.meta.outputs.version }}
  image: ${{ steps.reference.outputs.image }}
```

La première sortie contient la version de l'application.

La seconde contient la référence immuable de l'image
Docker publiée dans GHCR.

##### Génération de la référence immuable

Une nouvelle étape a été ajoutée au job `image` :

```yaml
- name: Génération de la référence immuable
  id: reference
  env:
    DIGEST: ${{ steps.build.outputs.digest }}
  run: |
    echo "image=ghcr.io/${GITHUB_REPOSITORY,,}@${DIGEST}" >> "$GITHUB_OUTPUT"
```

La variable `${GITHUB_REPOSITORY,,}` permet de convertir
le nom du dépôt en minuscules.

Le fichier `$GITHUB_OUTPUT` permet de transmettre
la référence de l'image aux jobs suivants.

##### Job de déploiement en recette

```yaml
deploy-recette:
  name: Deploy recette
  runs-on: ubuntu-latest
  needs: image

  environment: recette

  permissions:
    contents: read
    packages: read

  steps:
    - name: Checkout du dépôt
      uses: actions/checkout@v4

    - name: Connexion à GHCR
      uses: docker/login-action@v3
      with:
        registry: ghcr.io
        username: ${{ github.actor }}
        password: ${{ secrets.GITHUB_TOKEN }}

    - name: Déploiement en recette
      env:
        IMAGE: ${{ needs.image.outputs.image }}
      run: bash scripts/deploy.sh recette "$IMAGE"

    - name: Smoke test recette
      env:
        VERSION: ${{ needs.image.outputs.version }}
      run: bash scripts/smoke-test.sh "$VERSION"
```

Le job de recette dépend du job `image`.

Il récupère la référence immuable de l'image Docker,
déploie le conteneur puis vérifie la version
de l'application.

##### Job de déploiement en production

```yaml
deploy-production:
  name: Deploy production
  runs-on: ubuntu-latest
  needs: [image, deploy-recette]

  environment: production

  permissions:
    contents: read
    packages: read

  steps:
    - name: Checkout du dépôt
      uses: actions/checkout@v4

    - name: Connexion à GHCR
      uses: docker/login-action@v3
      with:
        registry: ghcr.io
        username: ${{ github.actor }}
        password: ${{ secrets.GITHUB_TOKEN }}

    - name: Déploiement en production
      env:
        IMAGE: ${{ needs.image.outputs.image }}
      run: bash scripts/deploy.sh production "$IMAGE"

    - name: Smoke test production
      env:
        VERSION: ${{ needs.image.outputs.version }}
      run: bash scripts/smoke-test.sh "$VERSION"

    - name: Résumé du déploiement
      env:
        IMAGE: ${{ needs.image.outputs.image }}
        VERSION: ${{ needs.image.outputs.version }}
      run: |
        {
          echo "## Déploiement en production"
          echo ""
          echo "| Indicateur | Valeur |"
          echo "|---|---|"
          echo "| Environnement | production |"
          echo "| Image | ${IMAGE} |"
          echo "| Version | ${VERSION} |"
          echo "| Commit | ${GITHUB_SHA} |"
          echo "| Auteur | $(git log -1 --format=%an) |"
          echo "| Déclencheur | ${GITHUB_ACTOR} |"
          echo "| Statut | Succès |"
        } >> "$GITHUB_STEP_SUMMARY"
```

Le déploiement en production dépend de la réussite
des jobs `image` et `deploy-recette`.

L'environnement `production` impose également
une approbation humaine avant son exécution.

Le résumé généré dans `$GITHUB_STEP_SUMMARY`
permet d'améliorer la traçabilité du déploiement.

##### Gestion des permissions

Le principe du moindre privilège est appliqué
individuellement à chaque job.

| Permission | image | deploy-recette | deploy-production |
|---|---|---|---|
| contents | read | read | read |
| packages | write | read | read |
| Autres permissions | Aucune | Aucune | Aucune |

Seul le job de construction dispose de la permission
d'écriture dans GitHub Container Registry.

Les jobs de déploiement disposent uniquement des
permissions nécessaires pour récupérer le code
source et télécharger les images.

##### Déploiement par digest

Les environnements utilisent une référence de
la forme suivante :

```text
ghcr.io/alissersdv/vincitasks@sha256:...
```

Cette méthode garantit que la recette et la
production utilisent exactement la même image.


##### Conclusion

Les scripts de déploiement et de smoke test
ont été validés localement.

Le pipeline CD permet désormais de transmettre
une image immuable entre les différentes étapes
du processus de déploiement.

---

#### Étape 7 – Dérouler le processus complet

##### Objectif

L'objectif de cette étape est de valider l'ensemble
du processus de déploiement continu :

1. Construction de l'image Docker.
2. Publication de l'image dans GHCR.
3. Déploiement automatique en recette.
4. Validation du smoke test.
5. Approbation humaine.
6. Déploiement en production.
7. Validation finale et traçabilité.

##### Première tentative de déploiement

Une première Pull Request a été créée depuis
la branche `feat/deploiement-continu`.

- Pull Request : #25.

Les scripts de déploiement et le fichier
`.gitattributes` ont été intégrés dans `main`.

Cependant, lors de l'exécution du pipeline CD #4,
seul le job de construction et de publication
Docker a été exécuté.

##### Analyse du problème

La configuration distante du workflow a été
inspectée avec la commande suivante :

```bash
git fetch origin
git show origin/main:.github/workflows/cd.yml
```

Cette vérification a montré que le fichier `cd.yml`
contenait encore la configuration de l'étape 3.

Les deux jobs de déploiement n'avaient pas été
intégrés dans le commit de la première Pull Request.

##### Correction du problème

Le workflow CD a été complété avec les sorties
du job `image` et les deux jobs de déploiement.

Une branche de correction a été créée :

```text
fix/jobs-deploiement
```

| Indicateur | Résultat |
|---|---|
| Commit de correction | ef22c95 |
| Fichier modifié | .github/workflows/cd.yml |
| Lignes ajoutées | 95 |
| Lignes supprimées | 1 |
| Pull Request | #26 |

La Pull Request #26 a ensuite été fusionnée
dans la branche principale.

##### Exécution du pipeline complet

La fusion de la Pull Request #26 a déclenché
automatiquement le pipeline CD #5.

Le pipeline contient désormais les trois jobs
attendus :

```text
Build and publish Docker image
             |
             v
       Deploy recette
             |
             v
    Approbation humaine
             |
             v
      Deploy production
```

##### Validation du déploiement en recette

Le job `Deploy recette` a été exécuté
automatiquement après la publication de l'image.

Le conteneur a été démarré à partir de la référence
immuable de l'image Docker.

Le smoke test a validé le fonctionnement de
l'application et sa version.

La réussite du job a permis de poursuivre le
processus de déploiement.

##### Attente d'approbation en production

Après la réussite du déploiement en recette,
le job `Deploy production` est passé en attente
d'approbation humaine.

Le message suivant a été affiché :

```text
Waiting for review: production needs approval
to start deploying changes.
```

Ce comportement confirme que les règles de
protection de l'environnement `production`
sont prises en compte par GitHub Actions.

La production ne peut pas être déployée
automatiquement sans validation.

![alt text](captures/jour2/image-16.png)

##### Approbation du déploiement

Le déploiement a été approuvé depuis
l'interface GitHub Actions.

La procédure d'approbation est la suivante :

Actions > CD > Summary > Review deployments
> production > Approve and deploy

Après cette validation, le job de déploiement
en production a été exécuté avec succès.

##### Résultats du pipeline CD #5

| Job | Durée | Statut |
|---|---:|---|
| Build and publish Docker image | 24 s | Success |
| Deploy recette | 10 s | Success |
| Deploy production | 10 s | Success |

| Indicateur | Résultat |
|---|---|
| Workflow | CD #5 |
| Pull Request | #26 |
| Commit de fusion | 45e8c7e |
| Branche | main |
| Durée totale | 4 min 11 s |
| Durée du build Docker | 8 s |
| Cache utilisé | 25 % |
| Nombre d'artefacts | 1 |
| Taille de l'artefact Docker Build | 43,57 Ko |
| Statut global | Success |

Les trois jobs se sont exécutés avec succès.

La durée totale comprend notamment le temps
d'attente de l'approbation humaine.
##### Comparaison des performances du build Docker

Les performances du pipeline CD #5 ont été
comparées avec celles du premier pipeline CD.

| Indicateur | CD #1 | CD #5 |
|---|---:|---:|
| Durée du job de construction | 36 s | 24 s |
| Durée du build Docker | 15 s | 8 s |
| Cache utilisé | 0 % | 25 % |
| Statut | Success | Success |

Le temps de construction Docker est passé
de 15 secondes à 8 secondes.

Calcul de la réduction observée :

```text
((15 - 8) / 15) × 100 = 46,67 %
```

Une réduction de 7 secondes, soit environ 46,67 %,
a été observée entre les deux constructions.

Le taux de cache est passé de 0 % à 25 %.



##### Traçabilité du déploiement

Le pipeline est configuré pour générer un résumé
de déploiement dans `$GITHUB_STEP_SUMMARY`.

Ce résumé contient les informations suivantes :

- Environnement cible.
- Référence immuable de l'image Docker.
- Version déployée.
- Identifiant du commit.
- Auteur du commit.
- Personne ayant déclenché le workflow.
- Statut du déploiement.

Cette configuration facilite l'identification
de la version déployée en cas d'incident.

##### Versionnement

| Indicateur | Résultat |
|---|---|
| Branche initiale | feat/deploiement-continu |
| Pull Request initiale | #25 |
| Branche de correction | fix/jobs-deploiement |
| Commit de correction | ef22c95 |
| Pull Request de correction | #26 |
| Commit de fusion | 45e8c7e |
| Pipeline final | CD #5 |
| Statut | Success |

- [Pull Request #25](https://github.com/alissersdv/vincitasks/pull/25)
- [Pull Request #26](https://github.com/alissersdv/vincitasks/pull/26)
- [Workflow CD](https://github.com/alissersdv/vincitasks/actions/workflows/cd.yml)



### TP 2C – Release automatique et rollback

#### Étape 8 – Automatiser la création des releases GitHub

##### Objectif

Automatiser la publication d'une release GitHub après un déploiement réussi en production, uniquement lorsqu'un tag de version est publié.

##### Configuration du workflow CD

Le fichier `.github/workflows/cd.yml` a été complété avec le job suivant :

```yaml
  release:
    name: Create GitHub Release
    runs-on: ubuntu-latest
    needs: deploy-production
    if: startsWith(github.ref, 'refs/tags/v')
    permissions:
      contents: write
    steps:
      - name: Checkout du dépôt
        uses: actions/checkout@v4
      - name: Publication de la release
        run: gh release create "$GITHUB_REF_NAME" --generate-notes --verify-tag
        env:
          GH_TOKEN: ${{ secrets.GITHUB_TOKEN }}
```

Le job dépend de la réussite du déploiement en production. La condition limite son exécution aux tags commençant par `v`. La permission `contents: write` autorise la création de la release et `--generate-notes` génère automatiquement les notes de version. L'option `--verify-tag` vérifie l'existence du tag.

##### Validation sur la branche principale

La branche `feat/release-automatique` a été intégrée via la Pull Request #28. Le pipeline CD #7 a confirmé que le job de publication est ignoré lors d'un push classique sur `main`.

| Job | Durée | Statut |
|---|---:|---|
| Build and publish Docker image | 26 s | Success |
| Deploy recette | 15 s | Success |
| Deploy production | 14 s | Success |
| Create GitHub Release | 0 s | Skipped |

Durée globale : 4 min 18 s. Commit de fusion : `4583f1f`.

![Pipeline CD avec release ignorée](captures/jour2/image-17.png)

##### Publication de la version v1.1.0

```bash
git fetch origin --tags
git tag -a v1.1.0 origin/main -m "Version 1.1.0 - Déploiement continu et release automatique"
git show --no-patch v1.1.0
git push origin v1.1.0
```

La release a été publiée automatiquement par `github-actions` après le déploiement en production.

| Indicateur | Résultat |
|---|---|
| Tag Git | v1.1.0 |
| Version Docker | 1.1.0 |
| Commit | 4583f1f |
| Publication | github-actions |
| Notes de version | Générées automatiquement |
| Changelog | v1.0.0...v1.1.0 |
| Pull Requests répertoriées | 5 (#24 à #28) |
| Statut | Latest |

![Release automatique v1.1.0](captures/jour2/image-18.png)

##### Justification du versionnement

Le passage de `v1.0.0` à `v1.1.0` correspond aux évolutions du processus de livraison : déploiements en recette et production, approbation humaine et publication automatique des releases. Dans le scénario du sujet, l'incrément mineur est associé à l'ajout de la priorité. Cette fonctionnalité était cependant déjà présente dans notre version `v1.0.0` depuis le Jour 1 ; elle ne constitue donc pas une nouvelle fonctionnalité applicative de cette release. L'incrément mineur est conservé pour respecter le scénario du TP.

- [Pull Request #28](https://github.com/alissersdv/vincitasks/pull/28)
- [Release v1.1.0](https://github.com/alissersdv/vincitasks/releases/tag/v1.1.0)

---

#### Étape 9 – Créer un workflow de rollback

##### Objectif

Permettre le redéploiement manuel d'une version antérieure de VinciTasks depuis GHCR, avec approbation humaine et contrôle de la version restaurée.

##### Configuration du workflow

Le fichier `.github/workflows/rollback.yml` a été créé sur la branche `feat/rollback`.

```yaml
name: Rollback

on:
  workflow_dispatch:
    inputs:
      version:
        description: "Version Docker à restaurer (exemple : 1.0.0)"
        required: true
        type: string

jobs:
  rollback:
    name: Rollback production
    runs-on: ubuntu-latest
    environment: production
    permissions:
      contents: read
      packages: read
    steps:
      - name: Checkout du dépôt
        uses: actions/checkout@v4
      - name: Connexion à GHCR
        uses: docker/login-action@v3
        with:
          registry: ghcr.io
          username: ${{ github.actor }}
          password: ${{ secrets.GITHUB_TOKEN }}
      - name: Vérification et récupération de l'image
        id: reference
        env:
          VERSION: ${{ inputs.version }}
        run: |
          IMAGE="ghcr.io/${GITHUB_REPOSITORY,,}:${VERSION}"
          if ! docker pull "$IMAGE"; then
            echo "::error::Image indisponible : $IMAGE"
            exit 1
          fi
          echo "image=$IMAGE" >> "$GITHUB_OUTPUT"
      - name: Rollback en production
        env:
          IMAGE: ${{ steps.reference.outputs.image }}
        run: bash scripts/deploy.sh production "$IMAGE"
      - name: Smoke test après rollback
        env:
          VERSION: ${{ inputs.version }}
        run: bash scripts/smoke-test.sh "$VERSION"
      - name: Résumé du rollback
        env:
          VERSION: ${{ inputs.version }}
          IMAGE: ${{ steps.reference.outputs.image }}
        run: |
          {
            echo "## Rollback en production"
            echo ""
            echo "| Indicateur | Valeur |"
            echo "|---|---|"
            echo "| Environnement | production |"
            echo "| Version restaurée | ${VERSION} |"
            echo "| Image | ${IMAGE} |"
            echo "| Déclencheur | ${GITHUB_ACTOR} |"
            echo "| Date UTC | $(date -u) |"
            echo "| Statut | Succès |"
          } >> "$GITHUB_STEP_SUMMARY"
```

##### Fonctionnement et sécurité

| Élément | Rôle |
|---|---|
| workflow_dispatch | Déclenchement manuel |
| inputs.version | Version obligatoire à restaurer |
| environment: production | Application des règles d'approbation |
| contents: read | Lecture du dépôt |
| packages: read | Téléchargement de l'image GHCR |
| docker pull | Vérification de la disponibilité de l'image |
| exit 1 | Échec explicite si l'image est indisponible |
| deploy.sh | Réutilisation du script de déploiement |
| smoke-test.sh | Vérification de la version restaurée |
| GITHUB_STEP_SUMMARY | Traçabilité de l'opération |

Le workflow utilise le tag Docker fourni. Contrairement à un digest, un tag peut être réaffecté. Une amélioration serait de résoudre le tag en digest avant le déploiement.

##### Validation de la Pull Request

| Indicateur | Résultat |
|---|---|
| Pull Request | #29 |
| Commit de fusion | 2c451d3 |
| Pipeline CI | #46 |
| Durée globale | 30 s |
| Lint (ruff) | Success |
| Tests Python 3.11 | Success |
| Tests Python 3.12 | Success |
| Artefacts | 2 |

![Validation CI de la Pull Request rollback](captures/jour2/image-19.png)

La réussite de la CI confirme les vérifications du projet, mais la validation fonctionnelle du rollback est réalisée à l'étape suivante.

- [Pull Request #29](https://github.com/alissersdv/vincitasks/pull/29)
- [Workflow Rollback](https://github.com/alissersdv/vincitasks/actions/workflows/rollback.yml)

---

#### Étape 10 – Simuler un incident en production

##### Scénario

Un incident fictif affectant la version `1.1.0` est simulé. La décision est prise de revenir à la version stable `1.0.0`. Aucun incident réel ni serveur permanent n'est utilisé : le rollback est testé sur un runner GitHub Actions temporaire.

##### Vérification de l'image précédente

```bash
docker buildx imagetools inspect ghcr.io/alissersdv/vincitasks:1.0.0
```

Résultats :

| Indicateur | Valeur |
|---|---|
| Image | ghcr.io/alissersdv/vincitasks:1.0.0 |
| Format | application/vnd.oci.image.index.v1+json |
| Plateforme applicative | linux/amd64 |
| Disponibilité | Confirmée |

```text
sha256:8d05066ca2f77b0fa5da61c128cfbc10c0968590dabf01bdac233b0d7bbee347
```

Le digest correspond à celui relevé lors de l'étape 4. Le manifeste `unknown/unknown` correspond à une attestation de construction et non à une plateforme d'exécution supplémentaire.

##### Déclenchement et mesure

L'heure de décision a été enregistrée sur le poste local :

```bash
date '+%Y-%m-%d %H:%M:%S %Z' | tee /tmp/vincitasks-rollback-debut.txt
```

Résultat :

```text
2026-12-01 15:01:32 CET
```

Le workflow a été déclenché depuis GitHub Actions avec la branche `main` et la version `1.0.0` (sans préfixe `v`). Après l'approbation du déploiement, l'image a été téléchargée et le smoke test exécuté.

##### Résultat du rollback

| Indicateur | Résultat |
|---|---|
| Environnement | production |
| Version restaurée | 1.0.0 |
| Image | ghcr.io/alissersdv/vincitasks:1.0.0 |
| Déclencheur | alissersdv |
| Commit du workflow | 2c451d3 |
| Durée globale affichée | 1 min 43 s |
| Durée du job | 10 s |
| Date du résumé | 01/12/2026 14:03:02 UTC |
| Statut | Success |

![Résultat et résumé du rollback](captures/jour2/image-20.png)

##### Vérification de l'heure de décision

```bash
cat /tmp/vincitasks-rollback-debut.txt
```

![Heure de décision du rollback](captures/jour2/image-21.png)

##### Récupération de l'heure exacte de fin du smoke test

```bash
RUN_ID=$(gh run list --workflow rollback.yml --limit 1 --json databaseId --jq '.[0].databaseId')

gh api "repos/alissersdv/vincitasks/actions/runs/$RUN_ID/jobs" \
  --jq '.jobs[].steps[] | select(.name == "Smoke test après rollback")'
```

Résultat obtenu :

```json
{
  "completed_at": "2026-12-01T14:03:02Z",
  "conclusion": "success",
  "name": "Smoke test après rollback",
  "number": 6,
  "started_at": "2026-12-01T14:03:00Z",
  "status": "completed"
}
```

##### Calcul du temps de restauration

Les heures UTC de GitHub ont été converties en CET (UTC+1).

| Événement | Heure CET |
|---|---|
| Décision du rollback | 15:01:32 |
| Début du smoke test | 15:03:00 |
| Fin du smoke test | 15:03:02 |



Le temps de restauration mesuré est de **1 minute et 30 secondes**, en incluant l'attente de validation humaine dans l'intervalle observé. La durée globale affichée par GitHub est de 1 minute et 43 secondes. 

##### Deux axes d'amélioration

1. Mettre en place une procédure d'approbation d'urgence avec des approbateurs disponibles afin de réduire le délai de validation sans supprimer le contrôle humain.
2. Précharger les images des versions stables sur les serveurs de production afin de réduire le temps de téléchargement lors d'un rollback sur une infrastructure réelle.

##### Conclusion

Le workflow de rollback a permis de déployer avec succès la version `1.0.0` et de vérifier sa disponibilité ainsi que sa version via le smoke test. La mesure obtenue constitue un temps de restauration observé dans le contexte du TP, et non une garantie de RTO sur une infrastructure réelle. Aucun test négatif distant avec une image inexistante n'a été documenté, même si le workflow prévoit son traitement.

---

### Conclusion du Jour 2

Les dix étapes techniques obligatoires ont permis de mettre en place une chaîne de livraison continue complète : construction d'une image Docker optimisée, publication dans GHCR, versionnement, déploiement par digest en recette et production, approbation humaine, smoke tests, releases automatiques et simulation de rollback.

La version `v1.1.0` a été publiée automatiquement. Le retour simulé à la version `1.0.0` a été validé avec un temps de restauration mesuré de 90 secondes. 

## Jour 3 – Sécurité dans le pipeline (secrets, SAST, SCA)

---

## TP 3A – Chasse aux secrets et durcissement

### Contexte et objectifs

L'objectif de cette partie est de sécuriser le projet VinciTasks et ses pipelines CI/CD conformément aux règles de la PSSI fictive fournie dans l'annexe A du sujet. Les travaux portent sur la détection des secrets, leur externalisation, les contrôles automatisés, le principe du moindre privilège et la surveillance des dépendances.

### Étape 1 – Inventaire des secrets

#### Environnement et outils

Les analyses ont été réalisées sous Linux avec Python 3.12.3, Bandit 1.9.4, pip-audit 2.10.1 et pre-commit 4.7.0. Gitleaks a été exécuté dans un conteneur Docker.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt -r requirements-dev.txt bandit pip-audit pre-commit
```

#### Analyse de l'historique Git avec Gitleaks

```bash
docker run --rm \
  -v "$PWD:/repo:ro" \
  zricethezav/gitleaks:latest \
  git /repo -v --redact
```

L'option `--redact` masque les valeurs détectées.

| Fichier et ligne | Règle Gitleaks | Classification | Justification |
|---|---|---|---|
| `app/config.py:10` | `generic-api-key` | Secret potentiel, vraisemblablement pédagogique | Clé d'accès codée en dur et entropie élevée (5,131556). Son caractère opérationnel ne peut pas être déterminé par le scan seul. |

| Indicateur | Résultat |
|---|---|
| Commits analysés | 35 |
| Volume analysé | 12,63 Mo |
| Durée du scan | 1,38 s |
| Secrets détectés | 1 |
| Commit concerné | `945a07d146ee9a13b243b696171f828fe6415a59` |

![scan GitLeaks ](captures/jour3/image-1.png)

#### Analyse statique avec Bandit

```bash
bandit -r app wsgi.py
bandit -r app wsgi.py -t B105
```

L'analyse ciblée sur la règle B105 a donné les résultats suivants :

| Fichier et ligne | Variable | Règle | Sévérité | Confiance |
|---|---|---|---|---|
| `app/config.py:8` | `SECRET_KEY` | B105 | Low | Medium |
| `app/config.py:10` | `STORAGE_SECRET_ACCESS_KEY` | B105 | Low | Medium |

Bandit a analysé 111 lignes de code et identifié deux alertes B105. Aucune alerte de sévérité Medium ou High n'a été remontée par cette analyse ciblée.

![scan Bandit ](captures/jour3/image-2.png)

#### Comparaison des outils

| Variable | Gitleaks | Bandit B105 |
|---|---|---|
| `SECRET_KEY` | Non détectée | Détectée |
| `STORAGE_ACCESS_KEY_ID` | Non détectée | Non détectée |
| `STORAGE_SECRET_ACCESS_KEY` | Détectée | Détectée |

Gitleaks recherche des motifs caractéristiques de secrets et des chaînes suspectes, notamment dans l'historique Git. Bandit analyse statiquement le code Python et détecte notamment des affectations de chaînes à des variables dont le nom évoque un secret. Les deux outils sont donc complémentaires. Une absence d'alerte ne garantit pas l'absence de secrets.

### Étape 2 – Procédure de remédiation

Si les secrets détectés étaient réels, la procédure suivante serait appliquée avant toute modification du code :

1. Révoquer immédiatement les secrets compromis et engager leur rotation.
2. Prévenir le RSSI, les responsables techniques et les propriétaires des services concernés.
3. Identifier les systèmes, comptes et applications utilisant ces secrets, ainsi que le périmètre des droits associés.
4. Générer de nouveaux secrets avec des droits minimaux et les stocker dans un gestionnaire de secrets sécurisé.
5. Mettre à jour les services autorisés et vérifier leur fonctionnement.
6. Examiner et préserver les journaux d'accès depuis la première exposition : connexions, adresses IP inhabituelles, appels API, opérations de stockage et éventuelles modifications non autorisées. Comparer les activités observées avec les usages légitimes et signaler les anomalies au RSSI.
7. Supprimer les valeurs codées en dur et externaliser les secrets.
8. Évaluer avec le RSSI la nécessité de réécrire l'historique Git.
9. Relancer les analyses et vérifier que les anciens identifiants sont inutilisables.
10. Documenter l'incident, les mesures correctives et les conclusions de l'investigation.

Conformément à la règle R1 de la PSSI, tout secret réel exposé doit être révoqué sous 24 heures.

#### Réécriture de l'historique Git

Une réécriture de l'historique peut supprimer les occurrences historiques des secrets des références Git traitées, notamment à l'aide de `git filter-repo`. Elle présente cependant des risques : modification des identifiants de commits, coordination des collaborateurs, perturbation des branches, tags et Pull Requests, et nécessité de traiter les copies et références restantes.

### Étape 3 – Externaliser les secrets

#### Modification de la configuration Python

Les trois valeurs codées en dur ont été remplacées par des variables d'environnement dans `app/config.py` :

```python
import os

SECRET_KEY = os.environ.get("SECRET_KEY", "")
STORAGE_ACCESS_KEY_ID = os.environ.get("STORAGE_ACCESS_KEY_ID", "")
STORAGE_SECRET_ACCESS_KEY = os.environ.get("STORAGE_SECRET_ACCESS_KEY", "")
```

Les valeurs sensibles ne figurent ainsi plus directement dans la configuration actuelle. 

#### Création du secret GitHub

Le secret `SECRET_KEY` est configuré dans l'environnement `production` via :

`Settings > Environments > production > Environment secrets`.

La génération d'une clé aléatoire peut être réalisée avec :

```bash
openssl rand -hex 32
```

La valeur du secret ne doit pas figurer dans le rapport ni dans les journaux du pipeline.

![secret KEY Github](captures/jour3/image-5.png)

#### Transmission du secret au conteneur

Le script `scripts/deploy.sh` a été modifié pour transmettre la variable d'environnement au conteneur :

```bash
docker run -d -e SECRET_KEY --name "vincitasks-${ENV_NAME}" \
  -p 8000:8000 "${IMAGE}"
```

Le secret est fourni à l'étape de déploiement en production dans `.github/workflows/cd.yml` :

```yaml
- name: Déploiement en production
  env:
    IMAGE: ${{ needs.image.outputs.image }}
    SECRET_KEY: ${{ secrets.SECRET_KEY }}
  run: bash scripts/deploy.sh production "$IMAGE"
```

Le workflow `.github/workflows/rollback.yml` a également été adapté :

```yaml
- name: Rollback en production
  env:
    IMAGE: ${{ steps.reference.outputs.image }}
    SECRET_KEY: ${{ secrets.SECRET_KEY }}
  run: bash scripts/deploy.sh production "$IMAGE"
```

Le secret est associé à l'environnement de production et n'est pas injecté dans l'image Docker lors de sa construction. Sa transmission a été configurée ; son utilisation effective lors d'un nouveau déploiement n'est pas démontrée par les résultats CI présentés ici.

#### Validation après correction

```bash
pytest -q
bandit -r app wsgi.py -t B105
bash -n scripts/deploy.sh
```

| Contrôle | Résultat |
|---|---|
| Tests pytest | 8 réussis sur 8 |
| Durée des tests | 0,18 s |
| Alertes Bandit B105 avant correction | 2 |
| Alertes Bandit B105 après correction | 0 |
| Syntaxe Bash du script de déploiement | Aucune erreur affichée |

![bandit 0](captures/jour3/image-4.png)

![Validation des tests après correction ](captures/jour3/image-6.png)

Les tests ne montrent aucune régression détectée et Bandit ne relève plus d'alerte B105 dans le code analysé.

### Étape 4 – Gitleaks en CI et en pre-commit

#### Intégration de Gitleaks dans GitHub Actions

Le workflow `.github/workflows/security.yml` a été créé pour déclencher un contrôle lors des Pull Requests et des push sur `main`. La configuration présentée ci-dessous intègre également le durcissement effectué à l'étape 5 :

```yaml
name: Security

on:
  push:
    branches:
      - main
  pull_request:
    branches:
      - main

permissions: {}

jobs:
  secrets:
    name: Secrets (gitleaks)
    runs-on: ubuntu-latest

    permissions:
      contents: read
      pull-requests: read

    steps:
      - uses: actions/checkout@11bd71901bbe5b1630ceea73d27597364c9af683 # v4.2.2
        with:
          fetch-depth: 0
          persist-credentials: false

      - uses: gitleaks/gitleaks-action@v2
        env:
          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
          GITLEAKS_ENABLE_COMMENTS: false
```

Le paramètre `fetch-depth: 0` récupère l'historique complet. Le périmètre effectivement analysé dépend du mode d'exécution de Gitleaks.

#### Détection du secret dans l'historique

Après suppression des valeurs du code source, une nouvelle analyse locale de l'historique a encore détecté le même secret : 35 commits analysés, 12,63 Mo, 1,16 seconde et une fuite détectée.


#### Configuration de .gitleaksignore

Une exception ciblée a été créée pour l'occurrence identifiée dans le cadre pédagogique :

```text
# 2026-12-02 - Secret pédagogique confirmé non opérationnel
945a07d146ee9a13b243b696171f828fe6415a59:app/config.py:generic-api-key:10
```

Le commentaire ci-dessus correspond à celui enregistré dans le fichier. Il ne constitue pas à lui seul une preuve de révocation ou de non-validité du secret auprès d'un fournisseur. L'exception n'efface pas l'occurrence historique et ne doit être utilisée pour un secret réel qu'après remédiation et validation appropriées.

![Empreinte du secret ignoré](captures/jour3/image-7.png)

Une nouvelle analyse a ensuite été exécutée :

```bash
docker run --rm \
  -v "$PWD:/repo:ro" \
  zricethezav/gitleaks:latest \
  git /repo -v --redact
```

| Indicateur | Résultat |
|---|---|
| Commits analysés | 35 |
| Durée | 1,14 s |
| Résultat | No leaks found |

![scan gitleaks no leak](captures/jour3/image-3.png)

Aucune fuite non ignorée n'a été détectée avec cette configuration.

#### Installation et configuration de pre-commit

Le fichier `.pre-commit-config.yaml` a été créé :

```yaml
repos:
  - repo: https://github.com/gitleaks/gitleaks
    rev: v8.24.2
    hooks:
      - id: gitleaks
```

Installation du hook local :

```bash
pre-commit install
pre-commit install-hooks
```

Le hook exécute Gitleaks avant la création d'un commit afin d'empêcher l'introduction accidentelle de secrets.

#### Simulation d'un commit contenant un faux secret

Un faux jeton GitHub, constitué du préfixe `ghp_` suivi de 36 caractères aléatoires, a été généré dans un fichier de test temporaire :

```bash
printf 'TOKEN="ghp_%s"\n' "$(openssl rand -hex 18)" > test-secret.txt
git add test-secret.txt
git commit -m "test: detection de secret fictif"
```

Résultat observé :

```text
Detect hardcoded secrets................................Failed
- hook id: gitleaks
- exit code: 1
RuleID: github-pat
File: test-secret.txt
Line: 1
```

| Contrôle | Résultat |
|---|---|
| Déclenchement du hook | Réussi |
| Règle de détection | `github-pat` |
| Fuites détectées | 1 |
| Code de retour | 1 |
| Commit | Refusé, comme attendu |

![Blocage commit gitleaks](captures/jour3/image-9.png)

Le fichier de test a ensuite été retiré de l'index et supprimé :

```bash
git restore --staged test-secret.txt
rm test-secret.txt
```

#### Validation du workflow Security

Le workflow Security #16 a été exécuté lors de la Pull Request #46.

| Indicateur | Résultat |
|---|---|
| Branche | `feat/securite-jour3` |
| Pull Request | #46 |
| Workflow | Security #16 |
| Durée totale | 13 s |
| Job Secrets (gitleaks) | 11 s |
| Artefacts | 1 |
| Résultat | No leaks detected |
| Statut | Success |

![Worflow secruity non leaks detected](captures/jour3/image-8.png)

Le contrôle automatisé de Gitleaks est opérationnel. L'analyse locale et l'analyse CI sont complémentaires : le hook protège le poste équipé, tandis que le workflow effectue un contrôle centralisé sur GitHub.

#### Secret scanning et Push protection

Le sujet demande d'activer les fonctionnalités de détection et de protection contre les push contenant des secrets lorsqu'elles sont disponibles dans `Settings > Code security`.

Leur disponibilité et leur activation effective ne sont pas confirmées par les éléments disponibles. Elles restent donc à vérifier dans les paramètres du dépôt. Le succès de Gitleaks ne prouve pas l'activation des protections natives de GitHub.

### Étape 5 – Durcir les workflows

#### Principe du moindre privilège

Les quatre workflows `ci.yml`, `cd.yml`, `rollback.yml` et `security.yml` ont été traités pour limiter les autorisations du `GITHUB_TOKEN`.

La configuration globale demandée est :

```yaml
permissions: {}
```

Les droits nécessaires sont ensuite attribués au niveau des jobs. Les permissions prévues et configurées lors du durcissement sont les suivantes :

| Workflow | Job | Permissions |
|---|---|---|
| CI | Lint et tests | `contents: read` |
| CD | image | `contents: read`, `packages: write` |
| CD | deploy-recette | `contents: read`, `packages: read` |
| CD | deploy-production | `contents: read`, `packages: read` |
| CD | release | `contents: write` |
| Rollback | rollback | `contents: read`, `packages: read` |
| Security | secrets | `contents: read`, `pull-requests: read` |

Le droit d'écriture sur les packages est réservé au job publiant l'image Docker. Le droit d'écriture sur le contenu est réservé au job de création de release.

Les commandes suivantes permettent de contrôler la configuration finale :

```bash
grep -n '^permissions:' .github/workflows/*.yml
grep -n -A 3 'permissions:' .github/workflows/*.yml
```

Le détail de la sortie du dernier contrôle global n'a pas été conservé parmi les résultats communiqués ; la réussite de la CI confirme le fonctionnement des jobs CI, mais ne suffit pas à elle seule à attester toutes les permissions finales.

#### Désactivation de la persistance des identifiants

Les étapes utilisant `actions/checkout` ont été configurées avec :

```yaml
with:
  persist-credentials: false
```

Cette configuration empêche l'action Checkout de conserver ses identifiants d'authentification Git pour les commandes suivantes. Aucun des jobs concernés n'a besoin d'effectuer un `git push`. La création de release utilise explicitement `GH_TOKEN`.

Vérification :

```bash
grep -n 'persist-credentials' .github/workflows/*.yml
```

La sortie observée montre huit occurrences réparties entre CI (2), CD (4), Rollback (1) et Security (1).

#### Épinglage des actions GitHub par SHA

Les SHA complets des versions utilisées ont été récupérés depuis les dépôts officiels :

```bash
gh api repos/actions/checkout/commits/v4.2.2 --jq '.sha'
gh api repos/actions/setup-python/commits/v5.6.0 --jq '.sha'
```

| Action | Version | SHA complet |
|---|---|---|
| `actions/checkout` | v4.2.2 | `11bd71901bbe5b1630ceea73d27597364c9af683` |
| `actions/setup-python` | v5.6.0 | `a26af69be951a213d495a4c3e4e4022e16d87065` |

Exemple de configuration :

```yaml
- uses: actions/checkout@11bd71901bbe5b1630ceea73d27597364c9af683 # v4.2.2
  with:
    persist-credentials: false
- uses: actions/setup-python@a26af69be951a213d495a4c3e4e4022e16d87065 # v5.6.0
```

L'épinglage par SHA fixe la révision exécutée et réduit le risque lié à la modification d'un tag. Les commentaires permettent de conserver la lisibilité des versions. Les deux actions explicitement demandées par le sujet ont été épinglées ; les autres actions n'ont pas toutes été épinglées dans cette partie.

#### Vérification des risques d'injection

```bash
grep -n 'github\.event' .github/workflows/*.yml
```

Le contrôle réalisé sur les workflows n'a remonté aucune expression `github.event` dans la sortie communiquée. Le risque visé est l'interpolation directe de données potentiellement contrôlées par un utilisateur dans une commande Shell. Lorsque de telles données sont nécessaires, elles doivent être transmises via une variable d'environnement et manipulées avec les précautions adaptées.

#### Validation de la syntaxe et des tests

Les quatre workflows, `.github/dependabot.yml` et `.pre-commit-config.yaml` ont été analysés avec PyYAML sans erreur de syntaxe signalée. Cette vérification ne remplace pas la validation du schéma GitHub Actions.

Les huit tests locaux sont également passés en 0,18 seconde.

#### Validation de la CI

| Indicateur | Résultat |
|---|---|
| Pull Request | #46 |
| Branche | `feat/securite-jour3` |
| Pipeline | CI #66 |
| Durée totale | 25 s |
| Lint (ruff) | Success – 9 s |
| Tests Python 3.11 | Success – 10 s |
| Tests Python 3.12 | Success – 11 s |
| Artefacts | 2 |
| Statut global | Success |

La CI et le workflow Security de la Pull Request #46 ont réussi. Aucune régression n'a été détectée par les contrôles exécutés.

### Étape 6 – Dependabot

#### Configuration de la surveillance des dépendances

Le fichier `.github/dependabot.yml` a été créé pour surveiller trois écosystèmes à une fréquence hebdomadaire :

```yaml
version: 2

updates:
  - package-ecosystem: "pip"
    directory: "/"
    schedule:
      interval: "weekly"

  - package-ecosystem: "github-actions"
    directory: "/"
    schedule:
      interval: "weekly"

  - package-ecosystem: "docker"
    directory: "/"
    schedule:
      interval: "weekly"
```

| Écosystème | Périmètre |
|---|---|
| pip | Dépendances Python |
| github-actions | Actions utilisées par les workflows |
| docker | Images de base du Dockerfile |

#### Observation des Pull Requests

```bash
gh pr list --author "app/dependabot" --state open
```

Dependabot a généré 13 Pull Requests ouvertes, numérotées de #33 à #45 lors de l'observation.

| Écosystème | Pull Requests | Nombre |
|---|---|---:|
| Python (pip) | #41 à #45 | 5 |
| GitHub Actions | #33, #34, #36 à #40 | 7 |
| Docker | #35 | 1 |
| **Total** | | **13** |

Les titres complets n'étant pas présents dans la sortie communiquée, ils ne sont pas reproduits. Les PR sont laissées ouvertes à ce stade, conformément au sujet, pour une analyse ultérieure avant toute fusion.

Dependabot automatise la proposition de mises à jour. Il ne garantit pas à lui seul l'absence de vulnérabilités ni la compatibilité des nouvelles versions ; les contrôles et la revue restent nécessaires.

### Bilan du TP 3A

| Contrôle | Résultat observé |
|---|---|
| Gitleaks initial | 1 secret potentiel |
| Bandit B105 initial | 2 alertes |
| Externalisation | 3 valeurs retirées du code actuel |
| Bandit B105 après correction | 0 alerte |
| Pytest | 8/8 réussis |
| Gitleaks après exception ciblée | 0 fuite non ignorée |
| Pre-commit | Commit de test refusé, code 1 |
| Security #16 | Success, 13 s |
| CI #66 | Success, 25 s |
| Dependabot | 13 PR ouvertes lors de l'observation |

Les travaux contribuent notamment aux règles R1 (gestion des secrets), R7 (moindre privilège) et R4 (automatisation de contrôles), sans démontrer à eux seuls une conformité intégrale à l'ensemble de la PSSI. La procédure de revue et d'approbation mise en place au Jour 2 contribue à R2. La surveillance des mises à jour participe à la démarche de réduction des vulnérabilités prévue par R3.

Les contrôles locaux et CI observés ont réussi. La confirmation de la fusion de la PR #46, la vérification finale des permissions de tous les jobs, l'activation de Secret scanning et Push protection si disponibles, ainsi que la validation d'un déploiement avec la nouvelle configuration du secret restent à documenter si elles n'ont pas déjà été réalisées.

- [Pull Request #46](https://github.com/alissersdv/vincitasks/pull/46)
- [Workflow Security](https://github.com/alissersdv/vincitasks/actions/workflows/security.yml)
- [Workflow CI](https://github.com/alissersdv/vincitasks/actions/workflows/ci.yml)

---

## TP 3B – Pipeline de sécurité



### Étape 7 – Compléter security.yml

#### Déclencheurs et permissions

Le fichier `.github/workflows/security.yml` est complété avec quatre déclencheurs :

```yaml
on:
  push:
    branches:
      - main
  pull_request:
    branches:
      - main
  schedule:
    - cron: "0 6 * * 1"
  workflow_dispatch:

permissions: {}
```

L'analyse est déclenchée à chaque push sur `main`, à chaque PR vers `main`, chaque lundi à 6 h UTC et manuellement. Les permissions sont attribuées au niveau de chaque job selon le principe du moindre privilège.

#### Organisation des jobs

| Job | Outil | Configuration | Bloquant |
|---|---|---|---|
| `secrets` | Gitleaks | Analyse de l'historique Git | Oui |
| `sast` | Semgrep | Règles Python et OWASP Top Ten, export SARIF | Non |
| `bandit` | Bandit | Analyse Python, seuil Medium | Oui |
| `sca` | pip-audit et Trivy FS | Audit Python ; Trivy HIGH/CRITICAL avec correctif disponible | Oui |
| `image` | Trivy Image et SBOM | Construction, scan HIGH/CRITICAL avec correctif, SBOM CycloneDX | Oui |

Les cinq jobs sont indépendants et peuvent s'exécuter en parallèle. Le job Semgrep dispose également de la permission `security-events: write` pour publier le rapport SARIF.

#### Analyse statique du code (SAST)

Semgrep est exécuté dans le conteneur `semgrep/semgrep` :

```bash
semgrep scan --config p/python --config p/owasp-top-ten \
  --sarif --output semgrep.sarif
```

Le rapport est archivé pendant 90 jours et publié avec `github/codeql-action/upload-sarif@v3`. Le job reste non bloquant conformément au sujet (`continue-on-error: true`).

L'analyse observée lors du run `46905233977` a exécuté 190 règles sur 28 fichiers et identifié 18 alertes. Le détail est présenté à l'étape 8.

Bandit est exécuté avec la commande suivante :

```bash
bandit -r app wsgi.py --severity-level medium
```

L'analyse de 111 lignes de code identifie trois alertes Medium et retourne un code de sortie 1, ce qui entraîne l'échec du job.

#### Analyse des dépendances (SCA)

```bash
pip-audit -r requirements.txt
```

Trivy est également configuré avec les paramètres suivants :

```yaml
scan-type: fs
scan-ref: .
severity: HIGH,CRITICAL
ignore-unfixed: true
exit-code: "1"
format: table
```

La condition `if: success() || failure()` permet à Trivy filesystem de s'exécuter même lorsque pip-audit échoue. Le job SCA reste en échec si l'un des contrôles bloquants échoue.

#### Analyse de l'image Docker et production du SBOM

```bash
docker build -t vincitasks:security .
```

L'image est analysée avec Trivy, avec les mêmes seuils que le scan filesystem. La génération du SBOM utilise le format CycloneDX et produit `sbom.cdx.json`. Le fichier est archivé sous le nom `sbom-vincitasks` avec une durée de conservation de 90 jours.



La condition a été corrigée :

```yaml
- name: Generation du SBOM CycloneDX
  if: always() && (steps.trivy.outcome == 'success' || steps.trivy.outcome == 'failure')
  uses: aquasecurity/trivy-action@ed142fd0673e97e23eac54620cfb913e5ce36c25 # v0.36.0
  with:
    scan-type: image
    image-ref: vincitasks:security
    format: cyclonedx
    output: sbom.cdx.json
    exit-code: "0"

- name: Archivage du SBOM
  if: always()
  uses: actions/upload-artifact@v4
  with:
    name: sbom-vincitasks
    path: sbom.cdx.json
    if-no-files-found: error
    retention-days: 90
```

Le code de sortie non nul de l'analyse de vulnérabilités n'est pas neutralisé. La génération du SBOM reste indépendante de ce résultat.

La correction est publiée dans le commit `efffb33` (`fix(security): generation du SBOM apres echec du scan`). Le hook pre-commit Gitleaks réussit avant le commit.

#### Validation des artefacts

```bash
gh api "repos/alissersdv/vincitasks/actions/runs/46906981662/artifacts" \
  --jq '.artifacts[] | {name,size_in_bytes,expired}'
```

| Artefact | Taille (octets) | Expiré |
|---|---:|---|
| `sbom-vincitasks` | 13 000 | Non |
| `semgrep-sarif` | 110 187 | Non |
| `gitleaks-results.sarif` | 6 772 | Non |

![artifact ](captures/jour3/image-11.png)


### Étape 8 – Rendre les contrôles obligatoires

#### Configuration de la protection de main

Un Ruleset nommé `Security - Main` est créé et activé sur la branche par défaut `main`. La liste de bypass est vide.

| Contrôle obligatoire | Origine |
|---|---|
| Lint (ruff) | CI existante |
| Tests (Python 3.11) | CI existante |
| Tests (Python 3.12) | CI existante |
| Secrets (gitleaks) | Security |
| Bandit | Security |
| SCA (pip-audit et Trivy) | Security |
| Image (Trivy et SBOM) | Security |

Semgrep n'est pas ajouté aux checks obligatoires, conformément au sujet.

#### Validation du blocage de la Pull Request

```bash
gh pr checks 48
```

La PR #48 présente six checks réussis et trois en échec. La dernière capture montre les durées suivantes pour les contrôles en échec : Bandit 10 s, SCA 29 s et Image 30 s. Les trois contrôles portent la mention `Required`. Les contrôles CI réussissent également.

![PR 48](captures/jour3/image-10.png)

![Required PR 48](captures/jour3/image-12.png)

La fusion ne peut pas être effectuée tant que ces contrôles obligatoires échouent. Une conversation non résolue constitue également un blocage indépendant, visible sur la PR. Aucun contournement de la protection n'est effectué.

#### Inventaire des problèmes détectés par Bandit

| Outil | Règle | Fichier et ligne | Sévérité | Confiance | Problème |
|---|---|---|---|---|---|
| Bandit | B104 | `wsgi.py:6` | Medium | Medium | Écoute sur toutes les interfaces réseau |
| Bandit | B608 | `app/routes.py:71` | Medium | Low | Construction d'une requête SQL par concaténation, risque d'injection |
| Bandit | B506 | `app/routes.py:79` | Medium | High | Chargement YAML non sécurisé |

Les trois alertes dépassent ou atteignent le seuil bloquant Medium. L'exposition réseau de B104 doit être appréciée selon le contexte d'exécution ; une alerte statique ne prouve pas à elle seule une exploitation.

#### Inventaire des problèmes détectés par Semgrep

L'inventaire ci-dessous correspond au rapport SARIF de 18 résultats extrait lors du run `46905233977`. Les niveaux individuels ne figurent pas dans l'extraction effectuée ; ils ne sont donc pas déduits arbitrairement.

| Outil | Règle (nom court) | Fichier | Lignes | Sévérité extraite | Nombre |
|---|---|---|---|---|---:|
| Semgrep | `dependabot-missing-cooldown` | `.github/dependabot.yml` | 4, 9, 14 | Non précisée | 3 |
| Semgrep | `github-actions-mutable-action-tag` | `.github/workflows/cd.yml` | 32, 35, 43, 52, 88, 122 | Non précisée | 6 |
| Semgrep | `github-actions-mutable-action-tag` | `.github/workflows/ci.yml` | 66 | Non précisée | 1 |
| Semgrep | `github-actions-mutable-action-tag` | `.github/workflows/rollback.yml` | 31 | Non précisée | 1 |
| Semgrep | `github-actions-mutable-action-tag` | `.github/workflows/security.yml` | 31, 63, 70, 167 | Non précisée | 4 |
| Semgrep | `tainted-sql-string` | `app/routes.py` | 71 | Non précisée | 1 |
| Semgrep | `avoid-pyyaml-load` | `app/routes.py` | 79 | Non précisée | 1 |
| Semgrep | `avoid_app_run_with_bad_host` | `wsgi.py` | 6 | Non précisée | 1 |
| **Total** | | | | | **18** |

Les 12 alertes concernant les tags mutables et les trois alertes concernant Dependabot portent sur la chaîne d'approvisionnement logicielle. Les trois alertes applicatives recoupent les emplacements signalés par Bandit.

#### Inventaire des vulnérabilités pip-audit

pip-audit signale 25 occurrences dans quatre paquets, dont 14 identifiants PYSEC distincts après déduplication. Les identifiants et versions correctives ci-dessous sont ceux des logs, et non une vérification indépendante des avis de sécurité. Le fichier audité est `requirements.txt` ; la sévérité individuelle n'est pas indiquée dans la sortie disponible.

| Outil | Dépendance | Version | Identifiant | Version corrective indiquée | Sévérité | Occurrences |
|---|---|---|---|---|---|---:|
| pip-audit | flask | `3.0.3` | `PYSEC-2026-2151` | `3.1.3` | Non précisée | 2 |
| pip-audit | werkzeug | `3.0.3` | `PYSEC-2026-2045` | `3.0.6` | Non précisée | 2 |
| pip-audit | werkzeug | `3.0.3` | `PYSEC-2026-1860` | `3.0.6` | Non précisée | 1 |
| pip-audit | werkzeug | `3.0.3` | `PYSEC-2026-2046` | `3.1.4` | Non précisée | 2 |
| pip-audit | werkzeug | `3.0.3` | `PYSEC-2026-2044` | `3.1.5` | Non précisée | 2 |
| pip-audit | werkzeug | `3.0.3` | `PYSEC-2026-2320` | `3.1.6` | Non précisée | 2 |
| pip-audit | werkzeug | `3.0.3` | `PYSEC-2026-3417` | `3.0.6` | Non précisée | 1 |
| pip-audit | werkzeug | `3.0.3` | `PYSEC-2026-4312` | `3.1.9` | Non précisée | 1 |
| pip-audit | jinja2 | `3.1.4` | `PYSEC-2026-1475` | `3.1.5` | Non précisée | 2 |
| pip-audit | jinja2 | `3.1.4` | `PYSEC-2026-1472` | `3.1.5` | Non précisée | 2 |
| pip-audit | jinja2 | `3.1.4` | `PYSEC-2026-1471` | `3.1.6` | Non précisée | 2 |
| pip-audit | requests | `2.31.0` | `PYSEC-2026-1873` | `2.32.0` | Non précisée | 2 |
| pip-audit | requests | `2.31.0` | `PYSEC-2026-1872` | `2.32.4` | Non précisée | 2 |
| pip-audit | requests | `2.31.0` | `PYSEC-2026-2275` | `2.33.0` | Non précisée | 2 |
| **Total** | | | **14 identifiants distincts** | | | **25** |

Le job SCA échoue en raison des alertes pip-audit. Trivy filesystem s'exécute néanmoins et retourne zéro vulnérabilité sur `requirements.txt` selon ses filtres HIGH/CRITICAL et `ignore-unfixed: true`. Cette différence ne démontre pas l'absence de vulnérabilités : les bases de données, les critères et les périmètres des outils peuvent différer.

#### Inventaire des vulnérabilités Trivy Image

| Outil | Composant | Identifiant | Sévérité | Version installée | Correctif indiqué |
|---|---|---|---|---|---|
| Trivy Image | `libzstd1` (Debian 13.8) | `CVE-2026-124851` | HIGH | `1.5.7+dfsg-1` | `1.5.7+dfsg-1+deb13u1` |

L'analyse de l'image `vincitasks:security` signale un risque de divulgation d'informations dans Zstandard. Le scan retourne un code 1. Le résultat concerne un paquet du système de l'image, et non un fichier source Python.

#### Consultation de GitHub Code scanning

L'onglet Security → Code scanning affiche initialement zéro alerte pour `main` et indique que cette branche n'a pas encore été analysée. Le nouveau workflow n'étant pas fusionné, les résultats sont associés à la PR #48.

```bash
gh api 'repos/alissersdv/vincitasks/code-scanning/analyses?ref=refs/pull/48/merge' \
  --jq '.[] | {tool: .tool.name, ref, results_count, error}'
```

| Outil | Référence | Nombre de résultats | Erreur |
|---|---|---:|---|
| Semgrep OSS | `refs/pull/48/merge` | 18 | Aucune |
| Semgrep OSS | `refs/pull/48/merge` | 18 | Aucune |
| Semgrep OSS | `refs/pull/48/merge` | 21 | Aucune |

La publication SARIF est confirmée par les logs (`Successfully uploaded results`, `Analysis upload status is complete`) et par l'API GitHub. Ces trois enregistrements ne doivent pas être additionnés. Le détail de l'analyse de 21 résultats n'a pas été extrait ; le tableau Semgrep documente donc les 18 résultats effectivement inventoriés.

Un avertissement de dépréciation de CodeQL Action v3 est présent. La publication a néanmoins réussi. Une migration vers v4 devra être étudiée ; aucune migration n'est affirmée ici.



Les vulnérabilités sont volontairement conservées pour la partie C. La PR #48 n'est pas fusionnée et la protection de `main` reste active.

- [Pull Request #48](https://github.com/alissersdv/vincitasks/pull/48)
- [Pipeline Security – exécution finale](https://github.com/alissersdv/vincitasks/actions/runs/46906981662)
- [Code scanning](https://github.com/alissersdv/vincitasks/security/code-scanning)
- [Rulesets](https://github.com/alissersdv/vincitasks/settings/rules)

---
## TP 3C — Remédiation, non-régression et conformité

### Étape 9 — Correction du code

Branche : `fix/securite`, créée depuis `origin/feat/security-pipeline`. Pull Request : [#50](https://github.com/alissersdv/vincitasks/pull/50).

La méthode RED → FIX → GREEN a été appliquée : création des tests dans `tests/test_security.py`, exécution sur le code vulnérable, correction, puis nouvelle exécution.

| Faille | Test de non-régression | Résultat avant | Correction | Résultat après |
|---|---|---|---|---|
| B608 — Injection SQL (`app/routes.py:71`) | `test_sql_injection` | Une tâche confidentielle est retournée au lieu d'une liste vide | Requête SQL paramétrée avec `?` et passage séparé de la valeur de recherche | PASS |
| B506 — Désérialisation YAML (`app/routes.py:79`) | `test_unsafe_yaml_rejected` | HTTP 201 au lieu de 400 | `yaml.safe_load`, interception de `yaml.YAMLError`, validation du type liste | PASS |
| B104 — Configuration du serveur (`wsgi.py:6`) | `test_development_server_security` | Debug activé et écoute sur toutes les interfaces | Debug désactivé et écoute sur `127.0.0.1` | PASS |

Le test YAML utilise un constructeur Python inoffensif (`builtins.str`) plutôt qu'une commande système : il vérifie que le chargeur refuse les balises Python non autorisées. Le test du serveur inspecte le code avec `ast`, sans démarrer le serveur. Gunicorn conserve son écoute sur toutes les interfaces à l'intérieur du conteneur, nécessaire à son accessibilité via le port publié ; ce n'est pas le serveur de développement Flask.

**RED :** 3 tests en échec en 0,15 s.

![Tests de sécurité avant correction](captures/jour3/image-13.png)

**GREEN :** 11 tests réussis en 0,21 s (8 fonctionnels et 3 de sécurité). Ruff : aucune erreur. Bandit : aucune alerte Medium ou High, 118 lignes analysées, aucune ligne exclue avec `#nosec`.

![Tests après correction](captures/jour3/image-14.png)

### Étape 10 — Mise à jour des dépendances

| Paquet | Version initiale | Version corrigée |
|---|---|---|
| Flask | 3.0.3 | 3.1.3 |
| Werkzeug | 3.0.3 | 3.1.9 |
| Jinja2 | 3.1.4 | 3.1.6 |
| requests | 2.31.0 | 2.33.0 |
| gunicorn | 22.0.0 | Inchangée |
| PyYAML | 6.0.2 | Inchangée |

Commandes de validation :

```bash
python -m pip install -r requirements.txt
python -m pip check
python -m pytest -q
pip-audit -r requirements.txt
```

Résultats : `No broken requirements found`, `11 passed in 0.24s`, `No known vulnerabilities found`. Les résultats valent pour les dépendances auditées et les bases de vulnérabilités disponibles au moment de l'analyse.

![Audit des dépendances après correction](captures/jour3/image-15.png)

#### Mise à jour de l'image Docker

La partie B avait signalé une vulnérabilité HIGH dans `libzstd1` (CVE-2026-124851 selon les logs de l'analyse). Le Dockerfile a été modifié dans le stage runtime, avant le passage à l'utilisateur non-root :

```dockerfile
RUN apt-get update \
    && apt-get upgrade -y \
    && rm -rf /var/lib/apt/lists/*
```

Le check Trivy Image réussit après cette modification : aucune vulnérabilité bloquante selon les seuils HIGH/CRITICAL et le filtre `ignore-unfixed: true`. La version exacte de `libzstd1` installée après correction n'a pas été relevée. L'image reste exécutée avec l'UID/GID 10001.

### Étape 11 — Documenter une exception

Le fichier `.trivyignore` contient uniquement un exemple commenté :

```text
# TP 3C - Exemple pedagogique de derogation PSSI R8
# Identifiant : CVE-20XX-0000 (fictif)
# Justification : absence de correctif applicable (simulation)
# Valide par : RSSI fictif
# Date de creation : 2026-12-02
# Date d'expiration : 2027-01-01
# Duree maximale : 30 jours
#
# Aucune exception active.
# Aucune vulnerabilite n'est ignoree.
```

Il ne s'agit pas d'une dérogation réelle. Aucun identifiant actif n'est ajouté au fichier et aucun seuil de contrôle n'est abaissé. Une véritable exception nécessiterait une validation du RSSI, une justification, une date d'expiration et un suivi.

### Validation du pipeline après remédiation

Pipeline Security : [46916759404](https://github.com/alissersdv/vincitasks/actions/runs/46916759404). PR [#50](https://github.com/alissersdv/vincitasks/pull/50).

| Contrôle | Durée | Résultat | Obligatoire |
|---|---:|---|---|
| Bandit | 9 s | Succès | Oui |
| Image (Trivy et SBOM) | 52 s | Succès | Oui |
| Lint (ruff) | 11 s | Succès | Oui |
| SAST (Semgrep) | 41 s | Succès | Non |
| SCA (pip-audit et Trivy) | 38 s | Succès | Oui |
| Secrets (gitleaks) | 11 s | Succès | Oui |
| Code scanning Semgrep OSS | 13 s | Succès | Non |
| Tests Python 3.11 | 16 s | Succès | Oui |
| Tests Python 3.12 | 22 s | Succès | Oui |

Bilan : 9 contrôles réussis, aucun échec, aucune annulation. Les sept contrôles obligatoires passent sans contournement des protections.

| Artefact | Taille (octets) | Statut |
|---|---:|---|
| `gitleaks-results.sarif` | 6 772 | Disponible, non expiré |
| `semgrep-sarif` | 109 503 | Disponible, non expiré |
| `sbom-vincitasks` | 13 152 | Disponible, non expiré |

La consultation de l'API Code scanning pour `refs/pull/50/merge` confirme 15 résultats Semgrep OSS sans erreur de publication. L'analyse de référence de la partie B comptait 18 résultats (une autre analyse en comptait 21). La diminution de 18 à 15 est un indicateur, pas une preuve d'identité des alertes restantes. Les 15 alertes résiduelles nécessitent un inventaire détaillé ; les alertes précédemment observées concernaient notamment les tags mutables des actions et le cooldown de Dependabot. Semgrep est volontairement non bloquant dans le TP.

### Étape 12 — Matrice de conformité PSSI

Référentiel : annexe A du sujet, PSSI VinciTasks fictive version 2.1. La matrice distingue les contrôles réellement mis en place de la conformité complète des processus.

| Règle | Contrôle automatisé / couverture | Où dans le pipeline | Preuve produite | Limite ou risque résiduel et proposition |
|---|---|---|---|---|
| R1 — Absence de secrets et révocation sous 24 h | Partielle : Gitleaks historique et pre-commit | `security.yml`, job `secrets` ; `.pre-commit-config.yaml` | SARIF Gitleaks, refus du faux jeton au commit | La détection ne garantit pas l'absence de tout secret. Une empreinte historique pédagogique est ignorée ; la révocation réelle n'est pas démontrée. Prévoir une procédure d'incident, une preuve de révocation et une vérification des journaux sous 24 h. |
| R2 — Revue distincte et approbation production | Couverte par les mécanismes configurés, sous réserve de leur application à chaque livraison | Protection de `main`, environnement `production` dans CD | PR avec checks requis ; approbation de production configurée au jour 2 | La revue et l'approbation restent humaines. Vérifier la distinction des approbateurs et conserver les preuves pour chaque livraison. |
| R3 — Aucune vulnérabilité HIGH/CRITICAL corrigible en production | Partielle : SCA et scan d'image bloquants | `security.yml`, jobs `sca` et `image` ; checks requis | pip-audit sans résultat, Trivy et PR #50 au vert | Le scan de PR ne garantit pas que le digest livré est celui analysé. Scanner le digest exact avant publication et promotion, avec une base à jour. |
| R4 — Analyse statique à chaque modification, Medium+ bloquant | Partielle : Bandit bloquant à partir de Medium ; Semgrep non bloquant | `security.yml`, jobs `bandit` et `sast` | Bandit 0 alerte ; SARIF Semgrep, 15 résultats résiduels | Semgrep non bloquant et déclenchement limité aux push/PR vers main, plus planification et manuel. Ajouter un seuil de blocage adapté et élargir la couverture si nécessaire. |
| R5 — Image minimale, maintenue, non-root et scannée avant publication | Partielle : image slim multi-stage, UID/GID 10001, scan Trivy | Dockerfile ; `security.yml`, job `image` | Dockerfile et scan réussi de la PR #50 | Le scan et le workflow CD sont indépendants ; l'ordre scan avant push du digest de livraison n'est pas garanti. Intégrer le scan bloquant au job de construction avant publication. |
| R6 — SBOM pour chaque version livrée | Partielle : génération CycloneDX et archivage 90 jours | `security.yml`, job `image` | Artefact `sbom-vincitasks` de 13 152 octets | Le SBOM de la PR n'est pas nécessairement celui du digest publié ; les tags de release ne sont pas un déclencheur du workflow Security. Générer et associer un SBOM au digest exact de chaque release. |
| R7 — Moindre privilège et gestion des secrets | Partielle : permissions globales vides, droits par job, secrets d'environnement | Workflows GitHub Actions, GitHub Secrets, `scripts/deploy.sh` | Configuration YAML, secret `SECRET_KEY` injecté en production | Des actions tierces restent référencées par tags mutables et les permissions des systèmes externes ne sont pas auditées. Épingler toutes les actions et contrôler régulièrement les droits et la rotation. |
| R8 — Dérogations justifiées, validées, limitées à 30 jours | Partielle : modèle documenté ; aucune exception active | `.trivyignore`, scan Trivy | Exemple fictif commenté avec expiration au 01/01/2027 | Pas de vérification automatique de l'approbation RSSI ni de l'expiration. Ajouter un registre et un contrôle de date bloquant. |
| R9 — Tests dynamiques de sécurité en recette avant production | Non couverte | Smoke test CD uniquement ; tests pytest en CI | Tests fonctionnels et tests de non-régression locaux/CI | Le smoke test et le client Flask ne constituent pas une analyse DAST en recette. Ajouter par exemple OWASP ZAP sur l'application de recette et bloquer la promotion en cas d'alerte qualifiée. |
| R10 — Journaux et preuves conservés au moins 90 jours | Partielle : rétention SARIF Semgrep et SBOM configurée à 90 jours | `actions/upload-artifact` dans `security.yml` | Artefacts disponibles et `retention-days: 90` dans le YAML | La rétention de tous les journaux, de Gitleaks et des autres workflows n'est pas vérifiée. Contrôler les réglages de rétention du dépôt et prévoir un archivage central des preuves. |

### Conclusion du jour 3

Le pipeline applique une démarche shift left : détection des secrets, analyse statique, audit des dépendances et scan de l'image, avec des contrôles obligatoires avant intégration. La PR #48 démontre le blocage initial (trois checks en échec) et la PR #50 démontre la remédiation (neuf checks réussis). Les tests de non-régression passent après correction sans désactivation des protections ni exception active. Les écarts résiduels de conformité sont documentés dans la matrice ; la conformité PSSI intégrale n'est pas revendiquée. La fusion dans `main` reste soumise à la revue et aux protections en vigueur.
## Jour 4 – DAST, non-régression, performance du pipeline


La branche `feat/dast-jour4` a été créée depuis `main` au commit `0fd0322`. Les ressources du professeur (`zap-rules.tsv`, `tests/test_iast.py`, `scripts/dora.py`) ont été extraites de `Ressources_TP4.zip`. Les tabulations du TSV ont été vérifiées avec `cat -T`.

### Étape 1 – DAST avec OWASP ZAP

Le DAST (Dynamic Application Security Testing) analyse une application en fonctionnement, contrairement au SAST qui analyse le code source. Le scan baseline ZAP repose principalement sur l'exploration et l'analyse passive des réponses HTTP ; il ne constitue pas un audit exhaustif de l'API.

#### Mise en place

Le workflow `.github/workflows/dast.yml` est déclenché par `workflow_run` après la réussite du CD sur `main`, ou manuellement par `workflow_dispatch`. Il récupère le SHA du CD déclencheur (ou le SHA du lancement manuel), construit l'image Docker, démarre VinciTasks sur `127.0.0.1:8000`, vérifie `/health`, crée une tâche de test puis analyse `/tasks`.

```bash
docker run --rm --network host \
  -v "$PWD/zap-reports:/zap/wrk:rw" \
  ghcr.io/zaproxy/zaproxy:stable \
  zap-baseline.py -t http://localhost:8000/tasks \
  -c zap-rules.tsv -r zap-rapport.html -J zap-rapport.json -I
```

Les rapports sont isolés dans un répertoire dédié, archivés avec `actions/upload-artifact` épinglée par SHA et conservés 90 jours. Les permissions du workflow sont minimales, et le conteneur applicatif est nettoyé en fin de job. L'option `-I` rend les avertissements non bloquants, sans neutraliser les règles `FAIL`.

#### Premier scan local (avant correction)

ZAP 2.17.1 a retourné un code de sortie 1 : 63 règles PASS, 1 FAIL, 3 WARN et 1 IGNORE. Le rapport recense cinq types d'alertes : aucune de niveau High, une Medium, trois Low et une Informational.

![Premier scan ZAP : règle bloquante et code de retour 1](captures/jour4/image.png)

![Rapport HTML ZAP avant correction](captures/jour4/image-1.png)

#### Analyse et politique de traitement des alertes

| ID | Alerte initiale | Risque | Décision initiale | Décision retenue | Justification |
|---|---|---|---|---|---|
| 10021 | X-Content-Type-Options absent | Low | FAIL | FAIL | Empêcher le MIME-sniffing ; contrôle obligatoire de durcissement. |
| 10038 | CSP absente | Medium | WARN | FAIL | Renforcer la protection côté navigateur ; politique plus restrictive que le fichier initial. |
| 10063 | Permissions-Policy absente | Low | WARN (par défaut) | WARN | L'API n'utilise pas les fonctions caméra, microphone ou géolocalisation ; correction préventive. |
| 90004 | Cross-Origin-Resource-Policy absente | Low | WARN (par défaut) | WARN | Améliorer l'isolation des ressources ; vérifier les besoins inter-origines avant un usage réel. |
| 10049 | Contenu susceptible d'être mis en cache | Informational | IGNORE | IGNORE | Alerte informative dans la recette simulée ; ajout de `no-store` pour réduire le risque de conservation de données. |

Ces choix contribuent à R9 : le contrôle dynamique détecte les écarts et distingue les anomalies bloquantes des avertissements. La sévérité ZAP et la décision de blocage sont deux notions différentes. IGNORE ne constitue pas une dérogation RSSI pour une vulnérabilité critique.

#### Validation sur GitHub Actions

La PR [#53](https://github.com/alissersdv/vincitasks/pull/53) a été fusionnée au commit `23f07cd`. Les exécutions suivantes ont été observées :

| Exécution | Déclencheur | Conclusion |
|---|---|---|
| [47089904546](https://github.com/alissersdv/vincitasks/actions/runs/47089904546) | Automatique après CD | Succès |
| [47090110034](https://github.com/alissersdv/vincitasks/actions/runs/47090110034) | Automatique après CD historique | Échec de configuration (voir étape 6) |
| [47090145659](https://github.com/alissersdv/vincitasks/actions/runs/47090145659) | Manuel | Succès |

![Exécutions automatiques et manuelles du DAST](captures/jour4/image-11.png)

L'artefact `rapports-dast` a été retrouvé, non expiré, avec une taille de 16 313 octets. Son téléchargement a confirmé la présence de `zap-rapport.html` (31 Kio) et `zap-rapport.json` (6,8 Kio).

![Artefacts DAST archivés](captures/jour4/image-10.png)

**Limite PSSI :** le workflow demandé s'exécute après le CD complet et reconstruit l'application depuis le commit concerné. Il ne garantit ni un contrôle du digest exact publié ni un blocage avant production. R9 reste partiellement couverte.

### Étape 2 – Correction et tests de non-régression

La fonction `create_app()` de `app/__init__.py` a été complétée par un traitement Flask `@app.after_request` pour appliquer les en-têtes à toutes les réponses, y compris les erreurs HTTP.

```python
@app.after_request
def add_security_headers(response):
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["Content-Security-Policy"] = "default-src 'none'"
    response.headers["Cache-Control"] = "no-store"
    response.headers["Cross-Origin-Resource-Policy"] = "same-origin"
    response.headers["Permissions-Policy"] = (
        "camera=(), microphone=(), geolocation=()"
    )
    return response
```

Les trois en-têtes obligatoires sont complétés par deux en-têtes de défense en profondeur. Le fichier `tests/test_en_tetes.py` vérifie les cinq valeurs sur `/health`, `/tasks`, `/tasks/search` et `/inexistant` (404).

La démarche RED → FIX → GREEN a donné les résultats suivants :

| Contrôle | Avant | Après |
|---|---:|---:|
| Tests des en-têtes | 4 failed (0,19 s) | 4 passed (0,09 s) |
| ZAP FAIL | 1 | 0 |
| ZAP WARN | 3 | 1 |
| ZAP IGNORE | 1 | 1 |
| ZAP PASS | 63 | 66 |
| Code de sortie ZAP | 1 | 0 |

![Quatre tests de non-régression réussis](captures/jour4/image-2.png)

Après reconstruction du conteneur, `curl -i http://localhost:8000/tasks` a confirmé les cinq en-têtes et un statut HTTP 200. Ruff et Bandit ont également réussi.

![Second scan ZAP : aucune règle bloquante et code de sortie 0](captures/jour4/image-3.png)

Un avertissement résiduel `10055` (CSP: Failure to Define Directive with No Fallback) subsiste sur des réponses 404 : certaines directives CSP ne disposent pas de repli sur `default-src`. Il est conservé en WARN par défaut, à traiter dans une prochaine itération (notamment `frame-ancestors`, `form-action` et `base-uri`, selon les besoins). La règle 10049 signale désormais un contenu non stockable. L'avertissement du spider sur `/` en 404 est cohérent avec l'absence de page d'accueil de l'API ; il limite néanmoins la couverture de l'exploration.

### Étape 3 – IAST pédagogique

#### Fonctionnement de la sonde (cinq lignes maximum)

`SondeConnexion` enveloppe la connexion SQLite et intercepte les appels à `execute()`.
Le test remplace `routes.get_db` avec `monkeypatch` pour instrumenter le puits SQL.
Les entrées utilisateur contiennent le marqueur `ZZTAINTZZ`, suivi jusqu'à la requête exécutée.
Si le marqueur apparaît dans le texte SQL, une alerte est ajoutée ; dans les paramètres liés, il reste une donnée.
Le test échoue si la liste des alertes n'est pas vide.

#### Démonstration avant et après correction

Un worktree temporaire sur le commit `efffb33` (avant remédiation du jour 3) permet de lancer le test sans modifier la branche de travail actuelle.

```bash
git worktree add --detach /tmp/vincitasks-iast-avant efffb33
cp tests/test_iast.py /tmp/vincitasks-iast-avant/tests/
(cd /tmp/vincitasks-iast-avant && python -m pytest tests/test_iast.py -v)
```

| Parcours | Ancien code | Code corrigé |
|---|---|---|
| POST `/tasks` | PASS | PASS |
| GET `/tasks/search` | FAIL | PASS |
| POST `/tasks/import` | PASS | PASS |
| Total | 1 failed, 2 passed | 3 passed |

![IAST sur la version vulnérable](captures/jour4/image-4.png)

![IAST sur la version corrigée](captures/jour4/image-5.png)

L'ancien code insérait directement la donnée dans le texte SQL. Le code corrigé utilise `SELECT * FROM tasks WHERE title LIKE ?` avec un paramètre lié séparé. La suite complète atteint 18 tests réussis en 0,35 s lors de la validation des optimisations, et Ruff ne signale aucune erreur.

#### Limites de l'IAST pédagogique

Cette sonde ne détecte pas la désérialisation YAML non sécurisée, le mode debug, les secrets codés en dur, les dépendances vulnérables, les en-têtes HTTP manquants ou les défauts de contrôle d'accès. Elle observe uniquement les appels SQL instrumentés des parcours testés et recherche un marqueur précis ; elle ne vérifie pas non plus les statuts HTTP des requêtes. Un test passant ne prouve donc pas l'absence de toute injection. Les contrôles SAST, SCA, DAST et les tests fonctionnels restent complémentaires.

### Étape 4 – Performance du pipeline

#### Optimisations appliquées

- **Concurrency dans Security** : groupe `security-${{ github.ref }}` et `cancel-in-progress: true`, afin d'annuler les analyses devenues obsolètes sur la même référence.
- **Cache Docker dans Security** : Buildx, `cache-from: type=gha,scope=security`, `cache-to: type=gha,mode=max,scope=security`, `load: true` et `push: false`, pour conserver une image locale analysable par Trivy. Les actions ajoutées sont épinglées par SHA.
- **Timeouts** : `timeout-minutes: 10` sur les deux jobs définis dans CI et les cinq jobs Security. Ils limitent les exécutions anormalement longues, sans accélérer directement les exécutions normales.

La CI disposait déjà du cache pip et de concurrency ; le CD disposait déjà du cache Docker. Ces éléments ne sont pas comptabilisés comme de nouvelles optimisations. Les filtres `paths-ignore` n'ont pas été ajoutés aux workflows obligatoires pour éviter des checks requis absents.

#### Mesures

Les durées initiales sont calculées sur cinq exécutions terminées de CI et Security (`createdAt` → `updatedAt`). Les deux nouveaux passages portent sur les mêmes runs de la PR #53 ; la relance est mesurée depuis `run_started_at`. Les périmètres et temps de file d'attente peuvent différer : les comparaisons sont indicatives.

| Workflow | Durée avant | Optimisation | Durée après |
|---|---:|---|---:|
| CI | 42,8 s (moyenne) | Timeout | 27 s puis 31 s ; moyenne 29 s |
| Security | 52,4 s (moyenne recalculée) | Concurrency, cache Docker, timeout | 66 s cache froid ; 46 s cache chaud |
| CD | 64 min 34 s (médiane de 4 succès initiaux) | Cache déjà existant ; aucune nouvelle optimisation | 1 min 46 s |
| DAST | Inexistant | Nouveau workflow, timeout 15 min | 1 min 25 s (manuel) |

| Mesure complémentaire | Premier passage | Relance |
|---|---:|---:|
| Job Image (Trivy et SBOM) | 63 s | 41 s |
| Run CI 47088433065 | 27 s | 31 s |
| Run Security 47088433114 | 66 s | 46 s |

Le deuxième passage Security réduit la durée de 30,3 % par rapport au premier et de 12,2 % par rapport à la moyenne initiale recalculée. Le job Image diminue de 34,9 %. La CI présente une réduction observée de 32,2 % en moyenne, sans preuve de causalité avec les timeouts. Les délais d'approbation humaine rendent les mesures CD non directement comparables (un ancien CD a duré 18 h 54 min 56 s).

![Durées après optimisation](captures/jour4/image-8.png)

Les logs attestent l'importation du cache GHA et neuf étapes `CACHED` (#8 à #16). Les caches Gitleaks et Trivy sont également utilisés mais préexistaient à cette optimisation. La réutilisation des couches OS doit être accompagnée d'une politique de reconstruction périodique pour intégrer les mises à jour de sécurité.

![Preuve de réutilisation du cache Docker](captures/jour4/image-9.png)

Les neuf checks de la PR #53 ont réussi : lint, tests Python 3.11 et 3.12, Gitleaks, Semgrep SAST, Bandit, SCA, Image/SBOM et Semgrep OSS. Les avertissements de dépréciation Node.js 20 sont non bloquants et constituent une piste de maintenance.

![Neuf checks GitHub réussis](captures/jour4/image-7.png)

### Étape 5 – Indicateurs DORA et SLO

Commande : `python scripts/dora.py --jours 7`.

```text
=== Indicateurs DORA sur 7 jours ===
Fréquence de déploiement : 13, soit 1.86 par jour
Délai de mise en production : médiane 4.2 min
Taux d'échec des changements : 8 % (1 rollback(s))
Temps de restauration (rollback) : médiane 1.7 min

=== Performance de la CI (95 exécutions) ===
Durée médiane : 0.5 min, p95 : 0.8 min
Taux de succès : 97 %
SLO 95 % des CI < 10 min : respecté
```

![Résultats DORA et SLO](captures/jour4/image-6.png)

#### Analyse critique du script fourni

| Indicateur | Hypothèse réelle du script | Limite et amélioration proposée |
|---|---|---|
| Deployment Frequency | Un workflow CD réussi compte comme un déploiement. | Les runners sont temporaires ; compter les déploiements réellement réalisés en production, en dédupliquant les versions. |
| Lead Time for Changes | Date du committer du SHA jusqu'à `updatedAt` du CD réussi. | Le SHA peut être un commit de fusion ; la mesure inclut l'attente d'approbation. Relier les changements individuels au déploiement réel. |
| Change Failure Rate | (CD en échec + tous les rollbacks terminés) / (CD réussis + CD en échec). | Peut compter des échecs avant production et compter deux fois un incident ; relier incidents et déploiements uniques. |
| Temps de restauration | `createdAt` → `updatedAt` des rollbacks réussis. | Ne mesure pas le délai de détection ni le retour réel du service ; utiliser la télémétrie et les horodatages d'incidents. |
| SLO CI | P95 des durées arrondies en minutes des CI terminées ; le code compare `p95 <= 10`. | Le seuil affiché est strictement inférieur à 10 min, mais le test accepte 10 min. Calculer directement la proportion des durées brutes strictement inférieures à 600 s. |

Le script limite la collecte à 200 runs par workflow et filtre sur la date de création. Il ne mesure pas un SLO de disponibilité de l'application. Les chiffres constituent donc des indicateurs pédagogiques, et non des mesures fiables d'une production réelle sans instrumentation complémentaire.

### Étape 6 – Analyse de cause principale (RCA)

#### Symptôme et composant défaillant

Le 3 décembre, le workflow DAST [47090110034](https://github.com/alissersdv/vincitasks/actions/runs/47090110034), job `DAST (OWASP ZAP)`, étape `Scan OWASP ZAP`, s'est arrêté avant le scan :

```text
cp: cannot stat 'zap-rules.tsv': No such file or directory
Process completed with exit code 1.
```

L'archivage a ensuite échoué car les rapports n'avaient pas été produits. Le composant défaillant relève de la configuration et de l'orchestration CI/CD, pas d'une vulnérabilité détectée dans l'application.

![Échec DAST : configuration ZAP absente](captures/jour4/image-12.png)

Le Checkout confirme le SHA `0fd032226ead04e2824a2517cb88c58826080aad`, correspondant au CD historique [46920601037](https://github.com/alissersdv/vincitasks/actions/runs/46920601037) de la PR #50. Celui-ci s'est terminé après l'introduction du DAST. Le nouveau CD [47089609059](https://github.com/alissersdv/vincitasks/actions/runs/47089609059) concerne le SHA `23f07cd776e58945d8ff9b35c4cb8f3a415a23e9` qui contient les fichiers ZAP.

#### Les cinq pourquoi

| Pourquoi ? | Réponse |
|---|---|
| 1. Pourquoi le scan a-t-il échoué ? | La commande de copie ne trouve pas `zap-rules.tsv`. |
| 2. Pourquoi ce fichier est-il absent ? | Le commit récupéré est antérieur à l'introduction du DAST. |
| 3. Pourquoi cette version a-t-elle été récupérée ? | Le Checkout utilise `github.event.workflow_run.head_sha` pour analyser la version concernée par le CD. |
| 4. Pourquoi l'ancien CD déclenche-t-il ce nouveau workflow ? | Le CD historique s'est terminé après l'intégration du DAST sur la branche par défaut. |
| 5. Pourquoi l'incompatibilité n'a-t-elle pas été détectée plus tôt ? | Aucun contrôle de disponibilité des prérequis DAST n'était prévu pour les versions historiques. |

**Cause principale :** absence de contrôle préalable de compatibilité entre la version analysée et les ressources nécessaires au nouveau workflow.

#### Correction et contrôle préventif

Un contrôle des prérequis est prévu immédiatement après le Checkout : afficher le SHA réellement analysé, vérifier l'existence de `zap-rules.tsv` et interrompre explicitement le job avant la construction Docker si le fichier est absent. L'étape ZAP reçoit l'identifiant `zap` et l'archivage est conditionné à son exécution effective (succès ou échec), sans masquer une alerte bloquante.

![Modification du workflow : contrôle préventif](captures/jour4/image-13.png)

Ce contrôle détecte l'incompatibilité plus tôt et évite une erreur secondaire d'archivage. Il ne rend pas les anciennes versions compatibles et ne doit pas transformer un scan non exécuté en validation de sécurité. La capture du contrôle ne constitue pas à elle seule une preuve de fusion ni de réussite de la nouvelle version du workflow ; la validation GitHub de cette dernière modification reste à confirmer.

### Actualisation de la matrice PSSI

Cette actualisation complète la matrice R1 à R10 du jour 3, sans transformer les contrôles partiels en conformité totale.

| Règle | Contrôle du jour 4 | Preuve | Limite |
|---|---|---|---|
| R3 | Trivy et pip-audit restent actifs après optimisation | PR #53, neuf checks réussis | Cache OS à rafraîchir régulièrement ; contrôle de l'image exacte livrée à renforcer. |
| R4 | Semgrep et Bandit conservés, IAST ajouté aux tests | PR #53, tests IAST | Semgrep demeure non bloquant ; IAST ne remplace pas le SAST. |
| R5 / R6 | Image analysée et SBOM CycloneDX archivé | Job Image réussi avec cache chaud | Pas de garantie nouvelle de contrôle du digest effectivement livré à chaque production. |
| R7 | Actions ajoutées épinglées, permissions minimales du DAST | Workflows versionnés | Toutes les actions historiques ne sont pas épinglées. |
| R9 | Scan dynamique ZAP, tests des en-têtes, rapports HTML/JSON | Exécutions DAST réussies et artefact | **Partiellement couverte** : analyse après CD, pas de barrière avant production. |
| R10 | Rapports DAST archivés 90 jours | Artefact `rapports-dast` | La conservation globale de tous les logs et preuves reste à vérifier. |

Pour couvrir R9, une évolution consisterait à scanner l'image immuable déployée en recette après son smoke test, puis à rendre le succès DAST obligatoire avant le job `deploy-production` et son approbation. Une couverture API plus complète pourrait utiliser une définition OpenAPI et des scénarios authentifiés adaptés.

### Bilan du jour 4

Les scans DAST local et GitHub, les tests de non-régression HTTP et IAST, les trois optimisations ainsi que les mesures DORA ont été réalisés. Les résultats confirment 18 tests locaux réussis et neuf checks réussis sur la PR #53 fusionnée. L'analyse RCA explique un échec réel de cohérence entre versions ; le contrôle préventif doit encore être validé sur GitHub.