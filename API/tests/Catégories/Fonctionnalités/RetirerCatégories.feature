# language: fr

Fonctionnalité: Retirer une catégorie
  En tant que modérateur
  Je veux retirer une catégorie
  Afin de supprimer une catégorie devenue inutile

  Scénario: Retirer une catégorie existante
    Étant donné les catégories de test existantes
    Quand je retire la catégorie avec l'identifiant 3001
    Alors le code de réponse pour les catégories est 204
    Et la réponse de suppression de catégorie ne contient aucun corps
    Et la catégorie avec l'identifiant 3001 est introuvable
    Et la catégorie avec l'identifiant 3002 existe toujours
    Et la liste des catégories contient 1 élément

  Scénario: Retirer une catégorie inexistante
    Étant donné les catégories de test existantes
    Quand je retire la catégorie avec l'identifiant 3999
    Alors le code de réponse pour les catégories est 404
    Et la réponse d'erreur des catégories contient un code et un message
    Et la catégorie avec l'identifiant 3001 existe toujours
    Et la catégorie avec l'identifiant 3002 existe toujours
    Et la liste des catégories contient 2 élément