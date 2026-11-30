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

![alt text](image.png)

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

![alt text](image-1.png)

Ce résultat confirme qu'il est obligatoire de passer
par une Pull Request pour modifier la branche principale.

Le commit local de test a ensuite été annulé :

```bash
git reset --keep origin/main
```

**Capture d'écran du refus :**

![Refus du push direct sur main](captures/refus-push-main.png)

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
![alt text](image-2.png)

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

![alt text](image-3.png)



#### Étape 9 – Échec volontaire d'un test

À compléter.

---

### TP 1C – Industrialisation du pipeline

#### Étape 10 – Deux jobs et une matrice Python

À compléter.

#### Étape 11 – Mise en cache des dépendances

À compléter.

#### Étape 12 – Vérifications obligatoires

À compléter.

#### Étape 13 – Badge CI et concurrency

À compléter.

## Jour 2 – Build, versionnement et déploiement continu

## Jour 3 – Sécurité dans le pipeline (secrets, SAST, SCA)

## Jour 4 – DAST, non-régression, performance du pipeline
