# language: fr
Fonctionnalité: Publier un article

  Scénario: Publier un article avec des données valides
    Soit des articles existants
    Quand je publie un article avec des données valides
    Alors le code de retour est 201
    Et l'article créé contient les informations envoyées

  Scénario: Publier un article avec un prix négatif
    Soit des articles existants
    Quand je publie un article avec un prix négatif
    Alors le code de retour est 400

  Scénario: Publier un article sans nom
    Soit des articles existants
    Quand je publie un article sans nom
    Alors le code de retour est 400
