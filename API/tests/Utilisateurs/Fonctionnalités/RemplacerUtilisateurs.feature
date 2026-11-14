# language: fr
Fonctionnalité: Remplacer un utilisateur

  Scénario: Remplacer un utilisateur existant en gardant son courriel
    Soit des utilisateurs existants
    Quand je remplace l'utilisateur 1002 par le prénom "Mia-Rose", le nom "Gagnon" et le courriel "mia@example.com"
    Alors le code de retour est 200
    Et l'utilisateur 1002 a le prénom "Mia-Rose"
    Et l'utilisateur 1002 a le rôle "membre"
    Et les utilisateurs contiennent 3 éléments

  Scénario: Remplacer un utilisateur qui n'existe pas le crée
    Soit des utilisateurs existants
    Quand je remplace l'utilisateur 1050 par le prénom "Lina", le nom "Côté" et le courriel "lina@example.com"
    Alors le code de retour est 201
    Et l'utilisateur 1050 a le prénom "Lina"
    Et les utilisateurs contiennent 4 éléments

  Scénario: Remplacer un utilisateur avec le courriel d'un autre
    Soit des utilisateurs existants
    Quand je remplace l'utilisateur 1002 par le prénom "Mia", le nom "Gagnon" et le courriel "camille@example.com"
    Alors le code de retour est 409
    Et le code d'erreur est "COURRIEL_EXISTANT"
    Et l'utilisateur 1002 a le prénom "Mia"

  Scénario: Remplacer un utilisateur avec un identifiant du corps différent du chemin
    Soit des utilisateurs existants
    Quand je remplace l'utilisateur 1002 avec un corps portant l'identifiant 1003
    Alors le code de retour est 400
    Et le code d'erreur est "IDENTIFIANT_INCOHERENT"
    Et les utilisateurs contiennent 3 éléments
