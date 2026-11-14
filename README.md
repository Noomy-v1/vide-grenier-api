# Vide Grenier — API REST

API REST d'une plateforme d'achat-vente de vêtements de seconde main entre particuliers, basée à Montréal. Projet d'équipe réalisé par six étudiantes et étudiants en Techniques de l'informatique (Cégep de Rosemont, cours *Services d'échange de données*), en collaboration avec le projet mobile Android du cours *Natives 3* qui consomme cette API.

**Stack :** Python 3.13 · FastAPI · Pydantic · pytest-bdd (Gherkin en français) · MariaDB 11.4 · Docker Compose · CI

> **Statut au 14 novembre 2026 — Sprint 3 en cours (remise le 20 novembre 2026).**
> Les 7 collections de l'API fonctionnent avec des données en mémoire et 158 tests de bout en bout. L'équipe est en train de refactoriser le code en trois couches et de brancher MariaDB.

## Sommaire

1. [Le service](#le-service)
2. [Où on en est (live)](#où-on-en-est-live)
3. [Qui fait quoi](#qui-fait-quoi)
4. [Architecture](#architecture)
5. [Lancer le projet](#lancer-le-projet)
6. [Tests](#tests)
7. [Façon de travailler](#façon-de-travailler)
8. [Parcours du projet](#parcours-du-projet)
9. [Reste à faire](#reste-à-faire)
10. [Licence](#licence)

## Le service

Les membres mettent en vente des articles, les consultent, les achètent et gèrent leurs échanges. Deux modes de remise : ramassage en personne par quartier ou livraison à domicile (frais fixes).

L'API gère sept collections : **utilisateurs, articles, catégories, quartiers, favoris, commandes, portefeuilles**.

Règles métier notables :

- Deux rôles : **membre** et **modérateur** (droits élargis sur les données de référence et la modération des annonces). La matrice complète est dans [`Droits acces.md`](Droits%20acces.md).
- Un article passe de « disponible » à « vendu » à l'achat ; l'acheteur est débité et le vendeur crédité dans son portefeuille.
- **Portefeuille** : aucun dépôt direct, il n'est alimenté que par les ventes. Le vendeur peut faire un retrait (annulable tant qu'il est en attente) ou payer un achat avec son solde.
- **Favoris** : un favori peut activer une notification de baisse de prix.
- Les erreurs ont toutes le même format : `{ "code": "...", "message": "..." }`.

Le contrat de l'API est décrit dans [`openapi.yml`](openapi.yml). Les récits d'usage et scénarios sont dans [`documentations/`](documentations).

## Où on en est (live)

### Sprint 1 — conception ✅

Contrat OpenAPI, récits d'usage, scénarios, matrice des droits d'accès, personas, diagrammes PlantUML (contexte, classes, composants, modèle relationnel).

### Sprint 2 — fonctionnalités et tests ✅

Les sept collections sont codées (données en mémoire) et couvertes par des tests de bout en bout rédigés en Gherkin. Règle d'équipe : la personne qui teste n'est pas celle qui a codé.

### Sprint 3 — refactorisation et persistance 🔄

Objectif : séparer le code en trois couches (Interface → Métier → Accès aux données), harmoniser les erreurs, brancher MariaDB et ajouter des tests par couche.

| Chantier | État |
| --- | --- |
| Plan de refactorisation (architecture cible, ordre de migration) | ✅ fusionné |
| Format d'erreur uniforme + exceptions métier + gestionnaires globaux | ✅ fusionné |
| Docker Compose avec MariaDB, scripts de création et de peuplement | ✅ fusionné |
| Tests automatisés sur base MariaDB (réinitialisation avant chaque test) | ✅ fusionné |
| Restructuration : un dossier par collection (DTO et tests) | ✅ fusionné |
| Annulation d'un retrait de portefeuille (`DELETE …/mouvements/{id}`) | ✅ fusionné |

Avancement de la couche Métier par collection :

| Collection | Couche Métier | Accès aux données (DAO MariaDB) |
| --- | --- | --- |
| Favoris | ✅ fusionné | ⏳ à faire |
| Portefeuilles | 🔄 en cours | ⏳ à faire |
| Catégories | ✅ fusionné | 🔄 en revue |
| Articles | ✅ fusionné | ⏳ à faire |
| Quartiers | 🔄 en revue | 🔄 en revue |
| Utilisateurs | 🔄 en revue | ⏳ à faire |
| Commandes | ⏳ à faire | ⏳ à faire |

Légende : ✅ terminé · 🔄 en cours ou en revue · ⏳ pas commencé.

## Qui fait quoi

Chaque collection a une responsable, qui la code, la refactorise et fait relire ses demandes de fusion par une personne différente.

| Personne | Collection(s) | Autres responsabilités |
| --- | --- | --- |
| Noémie Gil | Favoris, Portefeuilles | Plan de refactorisation, restructuration en dossiers par collection, modèle de la couche Métier (Favoris) pris comme pilote |
| Rose Alexandra Cirius | Utilisateurs | Format d'erreur uniforme et exceptions métier |
| Lady-Stephania Valdiviezo-Huamani | Articles | |
| Doha Hajji | Catégories | Corrections du contrat OpenAPI |
| Lawens Ceide | Commandes | |
| Izlia Gabriela Banegas | Quartiers | |

Le suivi détaillé (tickets, demandes de fusion, relectures) se fait dans le gestionnaire du dépôt GitLab de l'équipe.

## Architecture

```mermaid
flowchart LR
    Client["Client<br/>(app Android, Postman)"] --> Interface
    subgraph API["API FastAPI"]
        Interface["Interface<br/>Routeurs + DTO Pydantic"] --> Métier["Métier<br/>Services + exceptions"]
        Métier --> Accès["Accès aux données<br/>DAO"]
    end
    Accès --> BD[("MariaDB")]
    Interface -. "erreurs → {code, message}" .- Handler["Gestionnaires globaux"]
    Métier -. "lève" .-> Handler
```

| Couche | Dossier | Rôle |
| --- | --- | --- |
| Interface | `API/app/Interface` | Reçoit la requête, valide avec les DTO, appelle le service, répond. Aucune règle métier. |
| Métier | `API/app/Métier` | Règles et décisions de l'application. Lève des exceptions métier (400, 403, 404, 409) sans rien connaître de HTTP. |
| Accès aux données | `API/app/AccèsAuxDonnées` | Lecture et écriture des données (en mémoire aujourd'hui, MariaDB à la fin du sprint). |

Un seul endroit transforme les exceptions métier en réponses HTTP : `Interface/gestionnaires_erreurs.py`. La validation Pydantic donne un 400 (et non 422), au même format.

Plan détaillé : [`documentations/plan-refactorisation.md`](documentations/plan-refactorisation.md). Diagrammes : [`documentations/diagramme/`](documentations/diagramme).

Organisation par collection : `Interface/DTO/<Collection>/` pour les DTO et `tests/<Collection>/` pour les tests de bout en bout (avec leurs `.feature` dans `Fonctionnalités/`).

## Lancer le projet

Prérequis : Docker et Docker Compose.

```bash
cd API
cp .env.exemple .env     # puis choisir les valeurs de la base de données
docker compose up --build
```

- API : http://localhost:8080
- Documentation interactive : http://localhost:8080/docs

Variables de `.env` : `BD_HOTE`, `BD_NOM`, `BD_UTILISATEUR`, `BD_MOT_DE_PASSE` (voir [`API/README.md`](API/README.md)). Le fichier `.env` n'est jamais versionné.

## Tests

```bash
cd API
docker compose --profile tests run --rm tests
```

- **158 tests** passent (bout en bout en Gherkin français avec pytest-bdd, plus des tests unitaires sur les exceptions, les gestionnaires d'erreurs et la connexion à la base).
- Les scénarios sont écrits en français, par collection, dans `API/tests/<Collection>/Fonctionnalités/`.
- Règle : les tests de bout en bout existants doivent rester verts à chaque étape de la refactorisation.

## Façon de travailler

- Une branche par ticket, créée à partir de `dev`, et une demande de fusion par ticket vers `dev`.
- Chaque demande de fusion contient `Closes #<ticket>`, est relue par un seul relecteur principal (rotation dans l'équipe) et n'est jamais fusionnée par son auteur.
- Messages de commit : `#<ticket> <Collection> <endpoint> : description`.
- `dev` regroupe le travail en cours ; il est fusionné vers `main` à chaque remise de sprint.
- Intégration continue : validation des récits, génération des diagrammes, tests sur MariaDB.

## Parcours du projet

| Date | Étape |
| --- | --- |
| 25 septembre 2026 | Remise du Sprint 1 : contrat et conception |
| 29 octobre 2026 | Fin du Sprint 2 : sept collections codées et testées |
| 9 novembre 2026 | Plan de refactorisation fusionné |
| 10–13 novembre 2026 | Exceptions métier, Docker MariaDB, tests sur base de données, restructuration par collection |
| 20 novembre 2026 | Remise du Sprint 3 : refactorisation et persistance |

## Reste à faire

- [ ] Terminer la couche Métier : Portefeuilles, Quartiers, Utilisateurs, Commandes.
- [ ] Remplacer les données en mémoire par des DAO MariaDB, collection par collection, dans l'ordre imposé par les clés étrangères.
- [ ] Ajouter des tests unitaires par couche (Métier avec fausses dépendances, DAO sur la base de test).
- [ ] Aligner les routes de Favoris sur le contrat (`/utilisateurs/{id}/favoris`).
- [ ] Authentification JWT et contrôle des droits membre / modérateur.
- [ ] Paiement par carte en complément du solde du portefeuille (Stripe), côté application.
- [ ] Compléter la documentation d'utilisation de l'API (exemples de requêtes et de réponses).

## Licence

Code source sous licence [PolyForm Noncommercial 1.0.0](https://polyformproject.org/licenses/noncommercial/1.0.0/) : consultation, étude, modification et usage personnel ou éducatif autorisés ; toute exploitation commerciale est interdite. Les six coauteurs conservent les droits d'auteur et l'exclusivité de l'exploitation commerciale.

## Équipe

Noémie Gil · Rose Alexandra Cirius · Lady-Stephania Valdiviezo-Huamani · Lawens Ceide · Izlia Gabriela Banegas · Doha Hajji
