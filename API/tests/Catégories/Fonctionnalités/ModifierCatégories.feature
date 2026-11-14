# language: fr

Fonctionnalité: Modifier une catégorie
  En tant que modérateur
  Je veux modifier une catégorie
  Afin de mettre à jour son nom ou sa description

  Scénario: Modifier uniquement le nom
    Étant donné une catégorie existante avec l'identifiant 3001
    Quand je modifie la catégorie 3001 avec les données '{"nom": "Vestes"}'
    Alors le code de réponse pour les catégories est 200
    Et la catégorie 3001 possède le nom "Vestes" et la description "Manteaux et vestes"

  Scénario: Modifier uniquement la description
    Étant donné une catégorie existante avec l'identifiant 3001
    Quand je modifie la catégorie 3001 avec les données '{"description": "Vêtements pour hiver"}'
    Alors le code de réponse pour les catégories est 200
    Et la catégorie 3001 possède le nom "Manteaux" et la description "Vêtements pour hiver"

  Scénario: Modifier une catégorie inexistante
    Étant donné aucune catégorie existante
    Quand je modifie la catégorie 3999 avec les données '{"nom": "Vestes"}'
    Alors le code de réponse pour les catégories est 404
    Et la liste des catégories contient 0 élément

  Scénario: Refuser un nom vide
    Étant donné une catégorie existante avec l'identifiant 3001
    Quand je modifie la catégorie 3001 avec les données '{"nom": ""}'
    Alors le code de réponse pour les catégories est 400
    Et la catégorie 3001 possède le nom "Manteaux" et la description "Manteaux et vestes"

  Scénario: Refuser un nom déjà utilisé
    Étant donné les catégories de test existantes
    Quand je modifie la catégorie 3001 avec les données '{"nom": "Chaussures"}'
    Alors le code de réponse pour les catégories est 409
    Et la catégorie 3001 possède le nom "Manteaux" et la description "Manteaux et vestes"

  Scénario: Conserver le nom actuel
    Étant donné une catégorie existante avec l'identifiant 3001
    Quand je modifie la catégorie 3001 avec les données '{"nom": "Manteaux"}'
    Alors le code de réponse pour les catégories est 200
    Et la catégorie 3001 possède le nom "Manteaux" et la description "Manteaux et vestes"