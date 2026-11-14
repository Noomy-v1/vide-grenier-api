---
marp: true
theme: default
paginate: true
header: ''
footer: 'API Vide Grenier — Sprint 1'
style: |
  section {
    font-family: 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;
    color: #243447;
    padding: 40px 62px 54px;
    font-size: 22px;
    line-height: 1.28;
  }

  h1 {
    color: #17324d;
    font-size: 38px;
    margin-bottom: 20px;
  }

  h2 {
    color: #17324d;
    font-size: 29px;
    margin-bottom: 16px;
  }

  h3 {
    color: #17324d;
    font-size: 23px;
    margin-bottom: 10px;
  }

  ul {
    margin-top: 6px;
  }

  li {
    margin: 6px 0;
  }

  code {
    background: #f1f4f7;
    color: #172b3a;
    padding: 4px 9px;
    border-radius: 7px;
    font-family: 'Cascadia Code', Consolas, monospace;
    font-size: 0.92em;
  }

  strong {
    color: #172b3a;
  }

  .endpoint {
    display: inline-block;
    background: #f1f4f7;
    padding: 7px 13px;
    border-radius: 9px;
    margin: 3px 0;
  }

  .actors {
    margin-top: 12px;
    font-size: 18px;
  }

  .actors strong {
    font-weight: 700;
  }

  footer {
    font-size: 14px;
    color: #97a6b4;
  }

  section::after {
    font-size: 14px;
    color: #97a6b4;
  }

  .subtitle {
    color: #66788a;
    font-size: 22px;
  }

  .note {
    color: #66788a;
    font-size: 19px;
  }

  .title-slide {
    display: flex;
    flex-direction: column;
    justify-content: center;
  }

  .section-title {
    display: flex;
    align-items: center;
    height: 75%;
  }

  table {
    font-size: 19px;
  }

  th {
    background: #eef2f5;
  }
---

# API Vide Grenier

## Présentation — Sprint 1

**Équipe de développement**

Noémie Gil · Rose Alexandra Cirius · Lady-Stephania Valdiviezo-Huamani · Lawens Ceide · Izlia Gabriela Banegas · Doha Hajji

<div class="subtitle">Cégep de Rosemont — Services d’échange de données</div>

---

## Au programme

1. **Contexte du projet** — problème, écosystème et acteurs
2. **Une journée dans la vie de l’API**
3. **Les 7 collections** — utilisateurs, articles, commandes, catégories, favoris, quartiers, portefeuille
4. **Droits d’accès** — qui peut faire quoi ?
5. **Contrat OpenAPI** — de l’histoire au contrat
6. **Répartition du travail**
7. **Bilan du sprint** — acquis et questions ouvertes

---

## Contexte du projet

### Problématique

À Montréal, plusieurs friperies et magasins de vêtements d’occasion ne disposent pas de boutique en ligne.

De plus, les plateformes consacrées aux vide-greniers locaux sont peu nombreuses.

Il est donc plus difficile pour les citoyens de trouver une solution simple et accessible pour acheter ou vendre des articles de seconde main dans leur communauté, avec des transactions et des paiements sécurisés.

---

## Contexte du projet

### Répondre aux besoins d’une plateforme d’échange locale entre particuliers

Vide Grenier permet à des particuliers de Montréal d’acheter et de vendre des vêtements de seconde main.

Pour organiser les échanges, le système doit gérer :

- les **utilisateurs** et les **articles** mis en vente;
- les **catégories** et les **quartiers** comme données de référence;
- les **favoris**, les **commandes** et leur statut;
- le **portefeuille** et l’historique de ses mouvements.

**L’API centralise les données et les règles partagées par les applications du service.**

---

## Écosystème du service

### Interconnecter les applications du service

- **Application mobile Android** — les membres consultent le catalogue, publient des articles, gèrent leurs favoris et achètent;
- **Interface d’administration** — les modérateurs gèrent les données de référence et interviennent sur les annonces;
- **Autres clients éventuels** — Web ou iOS, selon les mêmes règles d’accès.

Le rôle **modérateur** ne correspond pas à un écran mobile dédié : il est vérifié directement par l’API, sans interface dédiée.

---

## Vue d’ensemble du contexte

### Acteurs et systèmes en présence

![width:500px](contexte-ecosysteme.png)

<div class="note">Diagramme généré automatiquement par le pipeline CI à partir de <code>contexte-ecosysteme.puml</code>.</div>

---

## Authentification

### Des droits différents selon le rôle

L’accès à l’API est protégé par **authentification JWT**, pour l’ensemble des points d’accès à l’exception de la création de compte.

Deux rôles sont définis :

- **membre**
- **modérateur**

Chaque rôle possède des droits distincts selon la ressource consultée ou modifiée.

---

## Une journée dans la vie de l’API

### Les personas

<div style="display:flex; gap:2rem; justify-content:center; align-items:flex-end; margin-top:2.5rem;">
  <div style="text-align:center;">
    <img src="images/personas/camille.png" width="160" />
    <p><strong>Camille</strong><br>Membre — vendeuse</p>
  </div>
  <div style="text-align:center;">
    <img src="images/personas/Mia.png" width="160" />
    <p><strong>Mia</strong><br>Membre — acheteuse</p>
  </div>
  <div style="text-align:center;">
    <img src="images/personas/Emilio.png" width="160" />
    <p><strong>Emilio</strong><br>Modérateur</p>
  </div>
</div>

Nous suivons ces trois personas à travers les 7 collections de l’API.

---

# Collection `utilisateurs`

---

## S'inscrire et découvrir une vendeuse

<img src="images/personas/camille.png" width="170" align="right" style="margin-left: 20px;" />

**Camille, vendeuse**, crée son compte membre. Plus tard, **Mia** parcourt le catalogue, repère un article qui l'intéresse et consulte le profil public de Camille, la vendeuse de cet article.

### Point d'accès

<div class="endpoint"><code>POST /utilisateurs</code></div><br>
<div class="endpoint"><code>GET /articles</code></div><br>
<div class="endpoint"><code>GET /utilisateurs/{id}</code></div>

### Ce que le récit nous apprend

- inscription réservée aux visiteurs, seule action non authentifiée du système;
- découverte d'une vendeuse via un article plutôt que par recherche directe;
- accès au profil public pour les membres authentifiés.

<div class="actors"><strong>Acteurs impliqués :</strong> membre · Application mobile<br>
<strong>Autres collections :</strong> <code>articles</code></div>

---

## Gérer son profil et consulter les dossiers

<img src="images/personas/Emilio.png" width="170" align="right" style="margin-left: 20px;" />

**Camille** met à jour son propre profil. Lors d’un litige, **Emilio, modérateur**, consulte le dossier complet d’un utilisateur.

### Point d’accès

<div class="endpoint"><code>PATCH /utilisateurs/{id}</code></div><br>
<div class="endpoint"><code>GET /utilisateurs/{id}</code> <span class="note">(vue modérateur)</span></div>

### Ce que le récit nous apprend

- un membre ne peut modifier que **son propre profil** (coordonnées, bio, photo — jamais son solde);
- le modérateur peut consulter le dossier complet de tout utilisateur (courriel, téléphone, adresse, solde, date de création);
- toute correction de solde passe par un mouvement de portefeuille, jamais par une modification directe du profil.

<div class="actors"><strong>Acteurs impliqués :</strong> membre · modérateur · Application mobile · Interface d’administration<br>
<strong>Autres collections :</strong> <code>portefeuille</code></div>

---

# Collection `articles`

---

## Parcourir le catalogue

<img src="images/personas/Mia.png" width="170" align="right" style="margin-left: 20px;" />

**Mia, acheteuse**, consulte le catalogue, le filtre par catégorie, quartier ou disponibilité, puis ouvre le détail d’un article.

### Point d’accès

<div class="endpoint"><code>GET /articles</code></div><br>
<div class="endpoint"><code>GET /articles/{id}</code></div>

### Ce que le récit nous apprend

- consultation réservée aux membres authentifiés (JWT requis sur tous les points d’accès);
- seuls les articles **disponibles** apparaissent par défaut;
- le détail peut présenter les photos, la marque, l’état, la couleur, la taille, le genre, le prix et le type de livraison.

<div class="actors"><strong>Acteurs impliqués :</strong> membre · Application mobile<br>
<strong>Autres collections :</strong> <code>categories</code> · <code>quartiers</code></div>

---

## Publier un article

<img src="images/personas/camille.png" width="170" align="right" style="margin-left: 20px;" />

**Camille, vendeuse**, met en vente un vêtement. Elle indique une catégorie, un quartier et une option de livraison à domicile, fixe un prix et ajoute des photos.

### Point d’accès

<div class="endpoint"><code>POST /articles</code></div>

### Ce que le récit nous apprend

- création réservée au rôle **membre**;
- le membre devient propriétaire de l’article créé;
- le statut initial est **« disponible »**.

<div class="actors"><strong>Acteurs impliqués :</strong> membre · Application mobile<br>
<strong>Autres collections :</strong> <code>categories</code> · <code>quartiers</code></div>

---

## Modifier ou retirer un article

<img src="images/personas/camille.png" width="170" align="right" style="margin-left: 20px;" />

**Camille** corrige le prix de son article. Plus tard, **Emilio** retire une annonce signalée pour non-conformité.

### Point d’accès

<div class="endpoint"><code>PATCH /articles/{id}</code></div><br>
<div class="endpoint"><code>DELETE /articles/{id}</code></div>

### Ce que le récit nous apprend

- modification et suppression réservées au **membre propriétaire**;
- le **modérateur** retire un article via son statut (« retiré »), sans jamais le supprimer, pour conserver une trace de l’intervention;
- un article **vendu** ne peut plus être modifié ni supprimé par son propriétaire.

<div class="actors"><strong>Acteurs impliqués :</strong> membre · modérateur · Application mobile · Interface d’administration</div>

---

# Collection `commandes`

---

## Commander un article

<img src="images/personas/Mia.png" width="170" align="right" style="margin-left: 20px;" />

Après avoir rechargé son portefeuille, **Mia, acheteuse**, commande l’article qu’elle avait ajouté à ses favoris.

### Point d’accès

<div class="endpoint"><code>POST /commandes</code></div>

### Ce que le récit nous apprend

- création réservée au rôle **membre**;
- statut initial : **« en attente »**, l’article ne devient « vendu » qu’au paiement;
- le mode de livraison (ramassage ou domicile) est choisi à la création.

<div class="actors"><strong>Acteurs impliqués :</strong> membre · Application mobile<br>
<strong>Autres collections :</strong> <code>articles</code> · <code>portefeuille</code></div>

---

## Payer, annuler et consulter une commande

<img src="images/personas/Mia.png" width="170" align="right" style="margin-left: 20px;" />

**Mia** paie sa commande à l’aide de son portefeuille : la commande passe à **« payée »**, son solde est débité, celui de **Camille** est crédité, et l’article passe à **« vendu »**. Une commande peut aussi être annulée avant paiement. **Emilio** consulte les commandes en cas de litige.

### Point d’accès

<div class="endpoint"><code>PATCH /commandes/{id}</code></div><br>
<div class="endpoint"><code>DELETE /commandes/{id}</code></div><br>
<div class="endpoint"><code>GET /commandes</code></div>

### Ce que le récit nous apprend

- le paiement est déclenché par l’**acheteur**, jamais par le vendeur;
- annulation possible uniquement tant que la commande est « en attente »;
- le modérateur voit toutes les commandes; un membre ne voit que les siennes (comme acheteur ou vendeur).

<div class="actors"><strong>Acteurs impliqués :</strong> membre · modérateur · Application mobile · Interface d’administration<br>
<strong>Autres collections :</strong> <code>portefeuille</code> · <code>articles</code> — passage à « vendu »</div>

---

# Collection `categories`

---

## Parcourir et consulter les catégories

<img src="images/personas/Mia.png" width="170" align="right" style="margin-left: 20px;" />

**Mia** veut filtrer le catalogue par type de vêtement. **Camille** vérifie la bonne catégorie avant de publier une annonce.

### Point d’accès

<div class="endpoint"><code>GET /categories</code></div><br>
<div class="endpoint"><code>GET /categories/{id}</code></div>

### Ce que le récit nous apprend

- consultation ouverte à tout membre authentifié;
- les catégories servent notamment au filtrage des articles.

<div class="actors"><strong>Acteurs impliqués :</strong> membre · Application mobile<br>
<strong>Autres collections :</strong> <code>articles</code></div>

---

## Gérer les catégories

<img src="images/personas/Emilio.png" width="170" align="right" style="margin-left: 20px;" />

**Emilio, modérateur**, ajoute une catégorie manquante, corrige un nom ou retire une catégorie inutilisée.

### Point d’accès

<div class="endpoint"><code>POST /categories</code></div><br>
<div class="endpoint"><code>PATCH /categories/{id}</code></div><br>
<div class="endpoint"><code>DELETE /categories/{id}</code></div>

### Ce que le récit nous apprend

- opérations réservées au rôle **modérateur**;
- une catégorie encore utilisée par des articles ne peut pas être supprimée **(règle à valider)**.

<div class="actors"><strong>Acteurs impliqués :</strong> modérateur · Interface d’administration</div>

---

# Collection `favoris`

---

## Ajouter, consulter et retirer un favori

<img src="images/personas/Mia.png" width="170" align="right" style="margin-left: 20px;" />

**Mia** ajoute un article à ses favoris, consulte sa liste plus tard, puis retire un article devenu indisponible.

### Point d’accès

<div class="endpoint"><code>POST /favoris</code></div><br>
<div class="endpoint"><code>GET /favoris</code></div><br>
<div class="endpoint"><code>DELETE /favoris/{id}</code></div>

### Ce que le récit nous apprend

- opérations réservées au rôle **membre**;
- un membre ne peut gérer que **ses propres favoris**;
- un article vendu ou retiré reste visible dans les favoris, mais est marqué comme indisponible **(règle à valider)**.

<div class="actors"><strong>Acteurs impliqués :</strong> membre · Application mobile<br>
<strong>Autres collections :</strong> <code>articles</code></div>

---

# Collection `quartiers`

---

## Rechercher des vendeuses par quartier

<img src="images/personas/Mia.png" width="170" align="right" style="margin-left: 20px;" />

**Mia** préfère les ramassages en personne. Avant de parcourir le catalogue, elle cherche quelles vendeuses sont actives dans son quartier pour limiter ses déplacements. Un article ou un profil référence aussi un quartier existant.

### Point d’accès

<div class="endpoint"><code>GET /utilisateurs?quartier={quartier}</code></div><br>
<div class="endpoint"><code>GET /quartiers</code></div><br>
<div class="endpoint"><code>GET /quartiers/{id}</code></div>

### Ce que le récit nous apprend

- la recherche de vendeuses par quartier est une action volontaire, distincte de la découverte d’une vendeuse via un article;
- les quartiers servent aussi au filtrage des articles et au calcul du ramassage en personne.

<div class="actors"><strong>Acteurs impliqués :</strong> membre · Application mobile<br>
<strong>Autres collections :</strong> <code>articles</code> · <code>utilisateurs</code></div>

---

## Gérer les quartiers

<img src="images/personas/Emilio.png" width="170" align="right" style="margin-left: 20px;" />

**Emilio** ajoute un nouveau quartier desservi, corrige son nom ou retire un quartier qui n’est plus utilisé.

### Point d’accès

<div class="endpoint"><code>POST /quartiers</code></div><br>
<div class="endpoint"><code>PATCH /quartiers/{id}</code></div><br>
<div class="endpoint"><code>DELETE /quartiers/{id}</code></div>

### Ce que le récit nous apprend

- opérations réservées au rôle **modérateur**;
- un quartier encore associé à des utilisateurs ou à des articles ne peut pas être supprimé **(règle à valider)**.

<div class="actors"><strong>Acteurs impliqués :</strong> modérateur · Interface d’administration</div>

---

# Collection `portefeuille`

---

## Déposer, retirer et consulter son solde

<img src="images/personas/Mia.png" width="170" align="right" style="margin-left: 20px;" />

**Mia** dépose un montant dans son portefeuille par carte de crédit ou PayPal avant de pouvoir acheter, puis consulte son solde et l’historique de ses mouvements. Plus tard, **Camille** demande le retrait de ses gains vers son compte bancaire.

### Point d’accès

<div class="endpoint"><code>GET /portefeuilles/me</code></div><br>
<div class="endpoint"><code>GET /portefeuilles/me/mouvements</code></div><br>
<div class="endpoint"><code>POST /portefeuilles/me/mouvements</code></div><br>
<div class="endpoint"><code>DELETE /portefeuilles/me/mouvements/{id}</code></div>

### Ce que le récit nous apprend

- opérations réservées au rôle **membre**, chacun sur son propre portefeuille;
- le solde est **calculé** à partir de l’historique des mouvements — jamais modifié directement;
- un retrait en attente peut être annulé; le montant est alors recrédité.

<div class="actors"><strong>Acteurs impliqués :</strong> membre · Application mobile</div>

---

## Corriger une erreur sur un portefeuille

<img src="images/personas/Emilio.png" width="170" align="right" style="margin-left: 20px;" />

**Camille** signale une erreur sur le montant crédité après une vente. **Emilio** consulte l’historique et enregistre un mouvement de correction — sans jamais modifier ou supprimer les mouvements existants.

### Point d’accès

<div class="endpoint"><code>GET /portefeuilles/{utilisateurId}/mouvements</code></div><br>
<div class="endpoint"><code>POST /portefeuilles/{utilisateurId}/mouvements</code></div>

### Ce que le récit nous apprend

- correction réservée au rôle **modérateur**, toujours sous forme d’un **nouveau mouvement**, jamais d’une modification rétroactive;
- chaque mouvement conserve une trace : vente créditée, achat débité, dépôt, retrait ou correction;
- le solde reste entièrement traçable à partir de l’historique, y compris après une intervention de modération.

<div class="actors"><strong>Acteurs impliqués :</strong> membre · modérateur · Interface d’administration</div>

---

## Qui peut faire quoi ?

| Collection | Lecture | Écriture — membre | Écriture — modérateur |
| :--- | :---: | :--- | :--- |
| `utilisateurs` | Profil public (membre) · dossier complet (modérateur) | Créer son compte, modifier son propre profil | Voir tous les dossiers |
| `articles` | Tout membre authentifié | CRUD sur ses propres articles | Retirer tout article (statut) |
| `commandes` | Ses propres commandes (membre) · toutes (modérateur) | Créer, payer, annuler les siennes | Voir toutes les commandes |
| `categories` | Tout membre authentifié | — | CRUD complet |

---

## Qui peut faire quoi ? — Suite

| Collection | Lecture | Écriture — membre | Écriture — modérateur |
| :--- | :---: | :--- | :--- |
| `favoris` | Ses propres favoris | CRUD sur ses propres favoris | — |
| `quartiers` | Tout membre authentifié | — | CRUD complet |
| `portefeuille` | Le sien (membre) · celui d’autrui (modérateur) | Déposer, retirer, consulter le sien | Ajouter un mouvement de correction |

<div class="note">La matrice détaillée, opération par opération, est conservée dans <code>documentation/droits-acces.md</code>.</div>

---

## Contrat OpenAPI — de l’histoire au contrat

Les décisions découvertes dans les récits se retrouvent dans `openapi.yml`.

<div style="text-align:center; margin-top:35px; font-size:26px;">

**Persona**  
↓  
**Action et scénario**  
↓  
**Récit utilisateur**  
↓  
**Point d’accès et données**  
↓  
**Droits et règles**  
↓  
**Contrat OpenAPI**

</div>

Le contrat décrit formellement l’API. La présentation et la documentation expliquent **pourquoi elle a cette forme**.

---

## Répartition du travail

| Membre | Collection |
| :--- | :--- |
| **Rose Alexandra Cirius** | `utilisateurs` |
| **Lady-Stephania Valdiviezo-Huamani** | `articles` |
| **Lawens Ceide** | `commandes` |
| **Doha Hajji** | `categories` |
| **Noemie Gil** | `favoris` |
| **Izlia Gabriela Banegas** | `quartiers` |
| **Noemie Gil** | `portefeuille` |

---

## Bilan du sprint 1

### Ce que le sprint nous a permis de définir

- le **problème**, l’écosystème et les acteurs;
- les **7 collections** et leurs opérations principales;
- les **points d’accès**, les vues et les premiers droits d’accès;
- une première version du **contrat OpenAPI**.

---

## Bilan du sprint 1

### Ce qui reste à définir ou à valider

- les règles métier signalées comme **« à valider »** : suppression de données de référence utilisées, comportement des favoris sur un article vendu, etc.;
- l’émission du jeton JWT (aucune route de connexion n’est encore documentée dans le contrat);
- le **format des réponses d’erreur**;
- l’**intégration avec l’équipe Natives 3** : contrat d’API et tests conjoints.

---

<!-- _paginate: false -->

# Merci !

## Questions ?