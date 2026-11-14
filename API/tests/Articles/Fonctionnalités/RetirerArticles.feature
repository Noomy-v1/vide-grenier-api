# language: fr
Fonctionnalité: Retirer un article

  Scénario: Supprimer un article existant
    Soit des articles existants
    Quand je supprime l'article 4001
    Alors le code de retour est 204
    Et la réponse est vide
    Et l'article 4001 n'existe plus

  Scénario: Supprimer un article inexistant
    Soit des articles existants
    Quand je supprime l'article 4999
    Alors le code de retour est 404
