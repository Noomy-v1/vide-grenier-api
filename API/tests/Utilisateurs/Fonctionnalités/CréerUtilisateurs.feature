# language: fr
Fonctionnalité: Créer un utilisateur

  Scénario: Créer un utilisateur sans fournir d'identifiant
    Soit des utilisateurs existants
    Quand je crée un utilisateur avec le prénom "Lina", le nom "Côté" et le courriel "lina@example.com"
    Alors le code de retour est 201
    Et l'utilisateur retourné a le prénom "Lina"
    Et l'utilisateur retourné a le rôle "membre"
    Et les utilisateurs contiennent 4 éléments

  Scénario: Créer un utilisateur avec un courriel déjà utilisé
    Soit des utilisateurs existants
    Quand je crée un utilisateur avec le prénom "Lina", le nom "Côté" et le courriel "camille@example.com"
    Alors le code de retour est 409
    Et le code d'erreur est "COURRIEL_EXISTANT"
    Et les utilisateurs contiennent 3 éléments
