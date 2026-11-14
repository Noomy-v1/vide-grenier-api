# language: fr

Fonctionnalité: Consulter les catégories
  En tant que membre
  Je veux consulter les catégories
  Afin de parcourir les catégories disponibles

  Scénario: Consulter une liste contenant une catégorie
    Étant donné une catégorie existante avec l'identifiant 3001
    Quand je demande la liste des catégories
    Alors le code de réponse pour les catégories est 200
    Et la liste retournée contient la catégorie avec l'identifiant 3001
    Et chaque catégorie retournée contient son identifiant, son nom et sa description

  Scénario: Consulter une liste vide
    Étant donné aucune catégorie existante
    Quand je demande la liste des catégories
    Alors le code de réponse pour les catégories est 200
    Et la liste des catégories retournée est vide

  Scénario: Consulter une catégorie existante
    Étant donné une catégorie existante avec l'identifiant 3001
    Quand je demande la catégorie avec l'identifiant 3001
    Alors le code de réponse pour les catégories est 200
    Et la catégorie retournée correspond à celle avec l'identifiant 3001

  Scénario: Consulter une catégorie inexistante
    Étant donné aucune catégorie existante
    Quand je demande la catégorie avec l'identifiant 3999
    Alors le code de réponse pour les catégories est 404   
        Et la réponse d'erreur des catégories contient un code et un message