# language: fr
Fonctionnalité: Modifier partiellement un utilisateur

  Scénario: Modifier la bio d'un utilisateur
    Soit des utilisateurs existants
    Quand je modifie la bio de l'utilisateur 1001 pour "Vendeuse de manteaux"
    Alors le code de retour est 200
    Et l'utilisateur 1001 a la bio "Vendeuse de manteaux"
    Et l'utilisateur 1001 garde le prénom "Camille"

  Scénario: Modifier un utilisateur inexistant
    Soit des utilisateurs existants
    Quand je modifie la bio de l'utilisateur 9999 pour "Vendeuse de manteaux"
    Alors le code de retour est 404
    Et le code d'erreur est "UTILISATEUR_INTROUVABLE"

  Scénario: Modifier le courriel avec celui d'un autre utilisateur
    Soit des utilisateurs existants
    Quand je modifie le courriel de l'utilisateur 1001 pour "mia@example.com"
    Alors le code de retour est 409
    Et le code d'erreur est "COURRIEL_EXISTANT"
