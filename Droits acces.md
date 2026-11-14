# Matrice des droits d'accès — Vide Grenier

Cette matrice donne une vue synthétique des autorisations de l'API. Elle complète le contrat OpenAPI : son objectif est de rendre visibles les décisions de conception, les différentes vues d'une ressource et les cas qui restent à analyser.

## Légende

- **✓** : opération autorisée;
- **—** : opération explicitement interdite;
- **U** : vue publique/limitée d'une ressource;
- **T** : vue complète/détaillée réservée à un rôle avec plus de droits;
- **à définir** : collection ou droit encore non tranché dans les récits.

## Utilisateurs

| Opération | Public | Membre | Modérateur |
|---|:---:|:---:|:---:|
| `POST /utilisateurs` (création de compte) | ✓ | — | — |
| `GET /utilisateurs/me` (son propre profil) | — | ✓ | — |
| `GET /utilisateurs/{id}` (profil d'un autre utilisateur) | — | U | T |
| `GET /utilisateurs?quartier=` (rechercher des vendeurs par quartier) | — | ✓ | ✓ |
| `GET /utilisateurs` (liste complète) | — | — | ✓ |
| `GET /utilisateurs?role=` | — | — | ✓ |
| `GET /utilisateurs?recherche=` | — | — | ✓ |
| `PATCH /utilisateurs/{id}` (coordonnées : téléphone, adresse) | — | ✓ (soi-même) | — |
| `PATCH /utilisateurs/{id}` (bio, photo) | — | ✓ (soi-même) | — |
| `DELETE /utilisateurs/{id}` | — | ✓ (soi-même) | ✓ |

### Particularités

`GET /utilisateurs/{id}` a deux vues distinctes selon qui consulte : un **membre** consultant le profil d'un autre utilisateur obtient une **vue publique** (identifiant, prénom, nom, photo, quartier, bio, rôle) ; un **modérateur** obtient le **dossier complet** (courriel, téléphone, adresse, rôle, solde de portefeuille, date de création).

Le solde du portefeuille n'est **jamais** modifiable via `PATCH /utilisateurs/{id}` : toute correction passe par la création d'un mouvement (voir table « Portefeuille » ci-dessous), afin de conserver la traçabilité complète des changements de solde.

`DELETE /utilisateurs/{id}` : un membre peut supprimer son propre compte; un modérateur peut supprimer tout compte selon les règles de modération.

### Angles morts à clarifier avec l'équipe

1. **Émission du jeton JWT.** Le contrat suppose une authentification par jeton Bearer, mais aucune route de connexion (login) n'est documentée dans l'OpenAPI. À ajouter formellement (ex. `POST /connexion`) avant l'implémentation.
2. **Suppression de son propre compte — récit manquant.** Le droit est déjà établi (README + OpenAPI), mais aucun récit n'a encore été rédigé pour ce cas précis (seule la suppression par un modérateur a un récit à ce jour).
3. **Suppression d'un compte ayant des ressources actives.** À confirmer : blocage (409) si articles disponibles ou commandes non finalisées, ou suppression en cascade ? (voir décision prise pour UTILISATEURS-011).

## Favoris

| Opération | Public | Membre | Modérateur |
|---|:---:|:---:|:---:|
| `GET /favoris` (liste de ses favoris) | — | ✓ | — |
| `GET /favoris?articleId=` (vérifier si un article y est déjà) | — | ✓ | — |
| `POST /favoris` | — | ✓ | — |
| `PATCH /favoris/{id}` (notification de baisse de prix) | — | ✓ (soi-même) | — |
| `DELETE /favoris/{id}` | — | ✓ (soi-même) | — |

### Particularités

Collection strictement personnelle : aucune opération n'est prévue pour le modérateur, un favori n'appartenant qu'à celui qui l'a créé.

## Portefeuille

| Opération | Public | Membre | Modérateur |
|---|:---:|:---:|:---:|
| `GET /portefeuilles/me` (son propre solde) | — | ✓ | — |
| `GET /portefeuilles/{id}` (solde d'un autre utilisateur) | — | — | ✓ |
| `GET /portefeuilles/me/mouvements` (son historique) | — | ✓ | — |
| `GET /portefeuilles/me/mouvements?type=` | — | ✓ | — |
| `GET /portefeuilles/{id}/mouvements` (historique d'un autre utilisateur) | — | — | ✓ |
| `POST /portefeuilles/me/mouvements` (dépôt) | — | ✓ | — |
| `POST /portefeuilles/me/mouvements` (retrait) | — | ✓ | — |
| `POST /portefeuilles/{id}/mouvements` (mouvement de correction) | — | — | ✓ |
| `DELETE /portefeuilles/me/mouvements/{id}` (annuler un retrait en attente) | — | ✓ (soi-même) | — |

### Particularités

Le solde est **toujours calculé** à partir de l'historique des mouvements — il n'existe aucune route pour l'écraser directement, ni pour le membre ni pour le modérateur.

Une correction par un modérateur **ajoute** un nouveau mouvement de type « correction » ; elle ne modifie ni ne supprime jamais un mouvement existant. C'est ce qui permet de retracer intégralement l'origine de chaque changement de solde, y compris les interventions de modération.

Toutes les opérations courantes (consulter, déposer, retirer, annuler un retrait) restent au membre lui-même ; le modérateur n'intervient que pour ajouter une correction suite à un signalement.

## Articles

| Opération | Public | Membre | Modérateur |
|---|:---:|:---:|:---:|
| `GET /articles` (liste, recherche, filtres) | — | ✓ | ✓ |
| `POST /articles` (publier) | — | ✓ | — |
| `GET /articles/{id}` | — | ✓ | ✓ |
| `PATCH /articles/{id}` (ses propres champs : titre, prix, photos, etc.) | — | ✓ (soi-même) | — |
| `PATCH /articles/{id}` (statut → "retire", modération) | — | — | ✓ |
| `DELETE /articles/{id}` | — | ✓ (soi-même, si aucune commande active) | — |

### Particularités

Le modérateur ne supprime jamais un article : il le retire de la vente via `PATCH` (statut `"retire"`), afin de conserver une trace de l'intervention plutôt que de faire disparaître la ressource.

## Catégories

| Opération | Public | Membre | Modérateur |
|---|:---:|:---:|:---:|
| `GET /categories` | — | ✓ | ✓ |
| `POST /categories` | — | — | ✓ |
| `GET /categories/{id}` | — | ✓ | ✓ |
| `PATCH /categories/{id}` | — | — | ✓ |
| `DELETE /categories/{id}` | — | — | ✓ (si aucun article associé) |

## Commandes

| Opération | Public | Membre | Modérateur |
|---|:---:|:---:|:---:|
| `GET /commandes` (ses propres commandes, en tant qu'acheteur ou vendeur) | — | ✓ | — |
| `GET /commandes` (toutes les commandes) | — | — | ✓ |
| `POST /commandes` (acheter) | — | ✓ | — |
| `GET /commandes/{id}` | — | ✓ (si partie prenante) | ✓ |
| `PATCH /commandes/{id}` (payer, statut → "payee") | — | ✓ (acheteur, soi-même) | — |
| `DELETE /commandes/{id}` (annuler, si "en_attente") | — | ✓ (acheteur, soi-même) | — |

### Particularités

Une commande "payee" ne peut pas être annulée directement par `DELETE` — voir l'angle mort correspondant plus bas.

## Quartiers **

| Opération | Public | Membre | Modérateur |
|---|:---:|:---:|:---:|
| `GET /quartiers` | — | à définir | à définir |
| `POST /quartiers` | — | à définir | à définir |
| `GET /quartiers/{id}` | — | à définir | à définir |
| `PATCH /quartiers/{id}` | — | à définir | à définir |
| `DELETE /quartiers/{id}` | — | à définir | à définir |

### Particularités

Seul le contrat OpenAPI définit ces routes (structure identique à Catégories : lecture ouverte, CRUD réservé au modérateur). Aucun scénario ni récit n'a encore été rédigé spécifiquement pour cette collection — à confirmer avant de considérer ces droits comme définitifs.

## Angles morts généraux à clarifier avec l'équipe

1. **Émission du jeton JWT.** Aucune route de connexion (login) n'est documentée dans l'OpenAPI, alors que toute l'API en dépend. À ajouter formellement avant l'implémentation.
2. **Suppression de son propre compte — récit manquant.** Le droit est déjà établi (README + OpenAPI), mais aucun récit n'a encore été rédigé pour ce cas précis.
3. **Suppression d'un compte ayant des ressources actives.** À confirmer : blocage (409) ou suppression en cascade ?
4. **Remboursement d'une commande déjà payée.** Un remboursement encadré par un modérateur doit exister si un article vendu est retiré après paiement (voir COMMANDES-SC-010), mais aucune route ni récit ne couvre ce cas à ce jour.
5. **Suppression d'un article référencé par des favoris.** Non tranché : cascade sur les favoris, ou blocage de la suppression ?
6. **Quartiers.** les droits présumés (identiques à Catégories) restent à valider.