# Plan de refactorisation – Sprint 3

Projet : API Vide Grenier
Échéance : 20 novembre 2026
Équipe : Noémie Gil, Rose Alexandra Cirius, Lady-Stephania Valdiviezo-Huamani, Lawens Ceide, Izlia Gabriela Banegas, Doha Hajji

Les constats ci-dessous viennent de la lecture de la branche dev au 5 novembre 2026.

## 1. Pourquoi refactoriser

Au sprint 2, nous avons créé les routes des sept collections avec des données en mémoire. Cela a permis de valider le contrat de l'API et de répartir le travail. Mais le prototype ne respecte pas encore l'architecture en trois couches annoncée, et il ne conserve pas les données.

Le sprint 3 transforme ce prototype en service fiable. La refactorisation ne modifie pas le contrat de l'API : elle change la façon dont le code le respecte.

## 2. État actuel

| Élément | Constat |
| --- | --- |
| Couches | Deux dossiers seulement : Interface (routeurs et DTO) et AccèsAuxDonnées (DonnéesMémoire). La couche Métier n'existe pas. |
| Routeurs | Ils manipulent directement les listes en mémoire (recherche, ajout, suppression) et appliquent eux-mêmes les règles et les réponses d'erreur. |
| Persistance | Un module de données en mémoire par collection, enregistré dans un registre que les tests réinitialisent. Aucune classe DAO. |
| Erreurs | Les codes 400, 404 et 409 sont utilisés. Six routeurs renvoient {code, message} ; le routeur des articles lève des HTTPException avec un champ detail. Le format n'est donc pas uniforme. |
| Contrat | openapi.yml déclare les codes 400, 401, 403, 404 et 409. |
| Validation | Des contraintes existent dans les DTO d'articles, de catégories, de quartiers et d'utilisateurs. Aucune n'a été repérée dans les DTO de création et de modification des favoris et des commandes. |
| Données provisoires | Les favoris et les commandes utilisent une liste articles_connus ; les articles ont une catégorie et un quartier à None. |
| Base de données | Scripts de génération et de population disponibles dans API/docker/bd (7 tables, base de test séparée), mais non utilisés par l'API. |
| Conteneurs | docker-compose.yml définit les services api et tests, sans conteneur de base de données. |
| Tests | Tests bout en bout par collection (pytest-bdd). Aucun test unitaire par couche. |
| CI | Le job de tests s'exécute sans base de données. |
| Documentation | Deux fichiers de diagramme de classes coexistent (classes_modele.puml et diagramme-classes.puml). |

## 3. Problèmes à corriger

1. La couche Métier est absente : la logique applicative vit dans les routeurs.
2. Les données ne sont pas persistantes et la base existante n'est pas utilisée.
3. Le format des erreurs n'est pas uniforme, et la validation de FastAPI renvoie son propre code, différent de celui du contrat.
4. Certaines données sont provisoires et ne reflètent pas les liens réels entre collections.
5. La validation des données échangées est incomplète.
6. Les tests ne vérifient pas chaque couche isolément.
7. L'API et la base de données ne s'exécutent pas ensemble dans l'orchestration Docker.

## 4. Architecture cible

Les dépendances vont uniquement vers le bas.

| Couche | Dossier | Responsabilité |
| --- | --- | --- |
| Interface | app/Interface (Routeurs, DTO) | Recevoir les requêtes, valider la forme des données, appeler le service, renvoyer le bon code HTTP |
| Métier | app/Métier (services, modèle) | Règles applicatives, validation de cohérence, exceptions métier |
| Accès aux données | app/AccèsAuxDonnées (DAO) | Lire et écrire dans MariaDB |

Règles :
- Le routeur ne contient aucune logique métier et n'accède jamais à la base.
- Le service ne connaît ni HTTP ni SQL.
- Le DAO ne contient aucune règle métier.
- Un service peut appeler le service d'une autre collection, jamais son routeur.
- La connexion à la base est obtenue à un seul endroit, avec une configuration lue dans des variables d'environnement.

## 5. Gestion des exceptions et des codes de retour

Chaque cas d'erreur prévu correspond à une exception de la couche métier, convertie en code HTTP par un gestionnaire global. Toutes les réponses d'erreur ont le format {code, message}.

| Situation | Code HTTP |
| --- | --- |
| Donnée invalide (forme ou valeur), y compris les erreurs de validation de FastAPI | 400 |
| Authentification manquante (traitée plus tard) | 401 |
| Action interdite pour cet acteur | 403 |
| Ressource introuvable | 404 |
| Doublon ou conflit (courriel déjà utilisé, favori existant) | 409 |
| Erreur imprévue | 500, sans détail interne |

Ces codes sont ceux que déclare openapi.yml. Le contrat sera vérifié route par route.

## 6. Validation des données

- Interface : types, longueurs, formats (courriel), valeurs permises (rôle, statut, mode de livraison), nombres positifs pour les montants.
- Métier : cohérence entre champs et avec les données existantes (courriel unique, article disponible, solde suffisant, identifiant du corps égal à celui du chemin).
- Base de données : clés étrangères et unicité, comme dernier filet de sécurité.

## 7. Stratégie de refactorisation

Les tests bout en bout existants servent de filet de sécurité : ils doivent rester verts à chaque fusion dans dev.

On procède en deux temps, qui peuvent se chevaucher :

1. Extraire la couche Métier en gardant les données en mémoire. Cette étape ne dépend pas de la base de données et peut commencer tout de suite. Favoris, dont le routeur est le plus petit, sert de collection pilote : sa structure devient le modèle des autres.
2. Remplacer les données en mémoire par des DAO MariaDB, dans l'ordre imposé par les clés étrangères :
   - vague 1 : Quartiers, Catégories, Utilisateurs ;
   - vague 2 : Articles ;
   - vague 3 : Favoris, Commandes, Portefeuilles.

Les listes provisoires (articles_connus, catégorie et quartier à None) disparaissent quand la collection Articles passe sur la base.

## 8. Stratégie de tests

| Niveau | Cible | Méthode |
| --- | --- | --- |
| Unitaire, interface | Routeurs et DTO | Service simulé |
| Unitaire, métier | Services | DAO simulé |
| Unitaire, accès aux données | DAO | Base de données de test |
| Bout en bout | Parcours complets | Scénarios Gherkin (pytest-bdd) contre la base de test |

Règles :
- La personne qui écrit les tests d'une collection est différente de celle qui la développe.
- Chaque test part d'un état connu de la base de test.
- Les tests n'utilisent jamais la base de développement.

## 9. Orchestration des conteneurs

| Composant | Rôle |
| --- | --- |
| api | API en mode développement, avec rechargement automatique |
| bd | MariaDB, générée et peuplée par les scripts de API/docker/bd, avec une base de développement et une base de test |
| tests | Exécution des tests contre la base de test |

Le pipeline CI utilise un service MariaDB équivalent.

## 10. Calendrier

| Période | Objectif |
| --- | --- |
| 5 au 9 novembre | Plan validé, tickets créés et assignés, fondations commencées (Docker et BD, connexion, format d'erreur), collection pilote Favoris |
| 10 au 15 novembre | Fondations et pilote fusionnés ; couche Métier des autres collections ; DAO de la vague 1 ; premiers tests unitaires |
| 16 au 19 novembre | DAO des vagues 2 et 3, tests, pipeline vert, README, diagrammes et contrat à jour |
| 20 novembre | Remise : la demande de fusion de dev vers main reste active pour la rétroaction |

## 11. Risques

| Risque | Mesure |
| --- | --- |
| Six implémentations différentes de la couche Métier | Collection pilote fusionnée en premier ; les autres suivent sa structure |
| Retard sur une collection dont d'autres dépendent (Quartiers puis Articles) | Date limite interne le 12 novembre pour le DAO de Quartiers ; la paire développeur et testeur peut se relayer |
| Fichiers communs modifiés par plusieurs personnes (conftest.py, docker-compose.yml, dependances.txt, openapi.yml) | Un seul responsable par fichier ; les autres lui demandent la modification |
| Dépendances entre collections lors du passage à la base | Ordre des vagues respecté ; données provisoires retirées seulement quand Articles est sur la base |
| Tests qui échouent dans le CI mais pas en local | Mêmes versions fixées partout, tests lancés dans Docker |
| Manque de temps pour les relectures | Un seul reviewer principal par demande de fusion |

## 12. Critères de réussite

- Les trois couches existent et leurs responsabilités sont respectées dans les sept collections.
- Toutes les collections fonctionnent avec la base de données.
- Toutes les erreurs ont le même format et les codes du contrat.
- Les données reçues sont validées selon les règles du contrat.
- Les tests unitaires de chaque couche et les tests bout en bout passent dans Docker et dans le pipeline.
- docker compose démarre l'API et la base de données en mode développement.
- README, diagrammes et contrat reflètent l'état réel du code.