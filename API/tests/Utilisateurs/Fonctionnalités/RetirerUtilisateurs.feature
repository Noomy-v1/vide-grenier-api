# language: fr
Fonctionnalité: Retirer un utilisateur

  Scénario: Retirer un utilisateur existant
    Soit des utilisateurs existants
    Quand je retire l'utilisateur 1002
    Alors le code de retour est 204
    Et l'utilisateur 1002 n'est plus accessible
    Et les utilisateurs contiennent 2 éléments

  Scénario: Retirer un utilisateur inexistant
    Soit des utilisateurs existants
    Quand je retire l'utilisateur 9999
    Alors le code de retour est 404
    Et le code d'erreur est "UTILISATEUR_INTROUVABLE"
    Et les utilisateurs contiennent 3 éléments
