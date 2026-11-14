# language: fr

Fonctionnalité: Créer une catégorie
  En tant que modérateur
  Je veux créer une catégorie
  Afin d'organiser les articles de la plateforme

  Scénario: Créer une catégorie valide
    Étant donné aucune catégorie existante
    Quand je crée une catégorie nommée "Accessoires" avec la description "Sacs et ceintures"
    Alors le code de réponse pour les catégories est 201
    Et la catégorie créée porte le nom "Accessoires"
    Et la catégorie créée a la description "Sacs et ceintures"
    Et la catégorie créée possède un identifiant
    Et la liste des catégories contient 1 élément


  Scénario: Créer une catégorie sans description
    Étant donné aucune catégorie existante
    Quand je crée une catégorie nommée "Accessoires" sans description
    Alors le code de réponse pour les catégories est 201
    Et la catégorie créée porte le nom "Accessoires"
    Et la catégorie créée possède un identifiant
    Et la liste des catégories contient 1 élément
    Et la description absente est omise dans les réponses des catégories

  Scénario: Refuser un nom déjà utilisé
    Étant donné une catégorie existante avec l'identifiant 3001
    Quand je crée une catégorie nommée "Manteaux" avec la description "Autre description"
    Alors le code de réponse pour les catégories est 409
    Et la liste des catégories contient 1 élément

  Scénario: Refuser une catégorie sans nom
    Étant donné aucune catégorie existante
    Quand je crée une catégorie sans nom
    Alors le code de réponse pour les catégories est 400
    Et la liste des catégories contient 0 élément

  Scénario: Refuser une catégorie avec un nom vide
    Étant donné aucune catégorie existante
    Quand je crée une catégorie nommée "" avec la description "Description"
    Alors le code de réponse pour les catégories est 400
    Et la réponse d'erreur des catégories contient un code et un message
    Et la liste des catégories contient 0 élément

  Scénario: Refuser une description nulle
    Étant donné aucune catégorie existante
    Quand je crée une catégorie avec une description nulle
    Alors le code de réponse pour les catégories est 400
    Et la réponse d'erreur des catégories contient un code et un message
    Et la liste des catégories contient 0 élément