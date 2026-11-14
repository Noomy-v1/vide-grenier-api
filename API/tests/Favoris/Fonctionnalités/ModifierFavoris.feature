# language: fr
Fonctionnalité: Modifier un favori

  Scénario: Activer la notification de baisse de prix
    Soit des favoris existants
    Quand j'active la notification du favori 6002
    Alors le code de retour est 200
    Et le favori 6002 a la notification activée

  Scénario: Désactiver la notification de baisse de prix
    Soit des favoris existants
    Quand je désactive la notification du favori 6001
    Alors le code de retour est 200
    Et le favori 6001 a la notification désactivée

  Scénario: Modifier un favori inexistant
    Soit des favoris existants
    Quand j'active la notification du favori 9999
    Alors le code de retour est 404
    Et le code d'erreur est "FAVORI_INTROUVABLE"