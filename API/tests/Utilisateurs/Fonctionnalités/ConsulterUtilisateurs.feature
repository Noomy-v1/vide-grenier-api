# language: fr
Fonctionnalité: Consulter les utilisateurs

  Scénario: Consulter la liste des utilisateurs
    Soit des utilisateurs existants
    Quand je consulte la liste des utilisateurs
    Alors le code de retour est 200
    Et la liste contient 3 utilisateurs

  Scénario: Consulter la liste quand il n'y a aucun utilisateur
    Soit aucun utilisateur existant
    Quand je consulte la liste des utilisateurs
    Alors le code de retour est 200
    Et la liste contient 0 utilisateurs

  Scénario: Consulter les utilisateurs d'un quartier
    Soit des utilisateurs existants
    Quand je consulte les utilisateurs du quartier 2001
    Alors le code de retour est 200
    Et la liste contient 2 utilisateurs

  Scénario: Filtrer les utilisateurs par rôle
    Soit des utilisateurs existants
    Quand je filtre les utilisateurs par le rôle "moderateur"
    Alors le code de retour est 200
    Et la liste contient 1 utilisateurs
    Et tous les utilisateurs retournés ont le rôle "moderateur"

  Scénario: Rechercher un utilisateur par son prénom
    Soit des utilisateurs existants
    Quand je recherche les utilisateurs avec le texte "mia"
    Alors le code de retour est 200
    Et la liste contient 1 utilisateurs

  Scénario: Consulter un utilisateur existant avec l'identifiant 1001
    Soit des utilisateurs existants
    Quand je consulte l'utilisateur 1001
    Alors le code de retour est 200
    Et l'utilisateur retourné a l'identifiant 1001
    Et l'utilisateur retourné a le prénom "Camille"

  Scénario: Consulter un utilisateur inexistant
    Soit des utilisateurs existants
    Quand je consulte l'utilisateur 9999
    Alors le code de retour est 404
    Et le code d'erreur est "UTILISATEUR_INTROUVABLE"
