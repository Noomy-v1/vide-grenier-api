# language: fr
Fonctionnalité: Supprimer un favori

  Scénario: Supprimer un favori
    Soit des favoris existants
    Quand je supprime le favori 6001
    Alors le code de retour est 204
    Et mes favoris contiennent 1 éléments

  Scénario: Supprimer un favori inexistant
    Soit des favoris existants
    Quand je supprime le favori 9999
    Alors le code de retour est 404
    Et le code d'erreur est "FAVORI_INTROUVABLE"
    Et mes favoris contiennent 2 éléments