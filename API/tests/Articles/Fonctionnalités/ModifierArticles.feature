# language: fr
Fonctionnalité: Modifier un article

  Scénario: Modifier le prix d'un article existant
    Soit des articles existants
    Quand je modifie le prix de l'article 4001 à 30
    Alors le code de retour est 200
    Et le prix de l'article retourné est 30

  Scénario: Modifier un article inexistant
    Soit des articles existants
    Quand je modifie le prix de l'article 4999 à 30
    Alors le code de retour est 404

  Scénario: Modifier un article avec un prix négatif
    Soit des articles existants
    Quand je modifie le prix de l'article 4001 à -10
    Alors le code de retour est 400
