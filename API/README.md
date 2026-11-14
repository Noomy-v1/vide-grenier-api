# API Vide-grenier : guide de développement

## Lancer l'API (mode développement)

La première fois, copier le fichier de configuration et remplir le mot de passe :

    cd API
    cp .env.exemple .env

Puis :

    docker compose up --build

Cette commande démarre l'API et la BD MariaDB. L'API répond sur http://localhost:8080 et la documentation sur http://localhost:8080/docs.

À la première création, la BD est générée et peuplée automatiquement par les scripts de `docker/bd` :
- `init.sql` crée la base de développement `vide_grenier` ;
- `init_test.sql` crée la base de test `vide_grenier_test`.

Les données sont conservées dans le volume `donnees_bd`. Pour repartir des données de départ :

    docker compose down -v

## Lancer les tests

    docker compose --profile tests run --rm tests

Le service `tests` utilise la base `vide_grenier_test`, jamais la base de développement.

## Base de données : configuration

L'API lit les paramètres de connexion dans ces variables d'environnement :

| Variable | Défaut | Rôle |
| --- | --- | --- |
| `BD_HOTE` | `bd` | Adresse du serveur MariaDB (nom du service dans docker-compose.yml) |
| `BD_PORT` | `3306` | Port du serveur |
| `BD_NOM` | | `vide_grenier` (développement) ou `vide_grenier_test` (tests) |
| `BD_UTILISATEUR` | | Compte MariaDB utilisé par l'API (`vide_grenier`, utilisé aussi par `init_test.sql`) |
| `BD_MOT_DE_PASSE` | | Mot de passe de ce compte |

Copier `.env.exemple` en `.env` et remplir le mot de passe. `.env` n'est pas versionné.

Dans un DAO :

    from app.AccèsAuxDonnées.connexion import obtenir_connexion

    with obtenir_connexion() as connexion:
        with connexion.cursor() as curseur:
            curseur.execute("SELECT * FROM quartier WHERE id = %s", (quartier_id,))
            quartier = curseur.fetchone()
        connexion.commit()

## Ajouter une collection

Chaque collection ajoute **ses propres fichiers** et ne modifie aucun fichier partagé :

| Rôle | Fichier |
| --- | --- |
| Modèle de réponse | `app/Interface/DTO/<Collection>Réponse.py` |
| Routeur (doit définir `routeur`) | `app/Interface/Routeurs/<Collection>Routeur.py` |
| Données en mémoire | `app/AccèsAuxDonnées/DonnéesMémoire/<collection>.py` |
| DAO | `app/AccèsAuxDonnées/DAO/<Collection>DAO.py` |
| Données de test | `tests/DonnéesTest/données<Collection>.py` |
| Étapes communes de la collection | `tests/Étapes/ÉtapesCommunes<Collection>.py` |
| Scénarios | `tests/Fonctionnalités/<Action><Collection>.feature` |
| Tests | `tests/test_BoutenBout<Action><Collection>.py` |

Les données en mémoire s'enregistrent dans le registre pour être restaurées après chaque test :

    from app.AccèsAuxDonnées.DonnéesMémoire.registre import enregistrer
    articles = enregistrer("articles", [ ... ])

## Règles d'équipe

- Une branche par personne et par collection, nommée `prénom-collection` (ex. `Noemie-Favoris`) ; ne pas modifier `main.py`, `conftest.py`, `docker-compose.yml`, `Dockerfile` sans prévenir.
- Les routeurs modifient leur liste en place (`append`, `remove`, `liste[i] = ...`).
- Identifiants de test : Utilisateur 1000, Quartier 2000, Catégorie 3000, Article 4000, Commande 5000, Favoris 6000, Portefeuille 7000.
- Phrases Gherkin propres à la collection (« un article existant avec l'identifiant 4001 »).
- Avant de fusionner : `docker compose --profile tests run --rm tests` doit tout réussir.
- Plan de refactorisation du sprint 3 : [documentations/plan-refactorisation.md](../documentations/plan-refactorisation.md)

## Commits

Chaque commit commence par le numéro du ticket, la collection et l'endpoint :

    #47 Favoris GET /favoris : consulter ses favoris

## Demandes de fusion et revues

- Une demande de fusion par branche, avec un `Closes #N` par ticket réglé (un par ligne).
- Un seul reviewer par demande de fusion, en rotation : Noémie → revue par Rose, Rose → Lady, Lady → Doha, Doha → Izlia, Izlia → Lawens, Lawens → Noémie.
- La revue se fait dans les 2 jours ouvrables ; la date limite est écrite dans la description.
- On ne fusionne pas sa propre demande de fusion : c'est le reviewer qui approuve.
- Étiquette `En revue` sur le ticket tant que la revue n'est pas terminée.

### Liste de vérification du reviewer

1. `docker compose --profile tests run --rm tests` : tous les tests passent.
2. Les fichiers sont dans les bons dossiers (tableau ci-dessus) et suivent la convention de nommage.
3. La route correspond à `openapi.yml` (chemin, méthode, codes de retour, champs).
4. Aucun fichier partagé n'est modifié sans raison (`main.py`, `conftest.py`, `docker-compose.yml`, `Dockerfile`).
