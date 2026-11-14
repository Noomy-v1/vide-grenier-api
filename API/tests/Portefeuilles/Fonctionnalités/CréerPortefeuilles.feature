# language: fr
Fonctionnalité: Créer un mouvement de portefeuille

  Scénario: Demander un retrait
    Soit des portefeuilles existants
    Quand je crée un mouvement de type retrait de 20.0 pour l'utilisateur 1001
    Alors le code de retour est 201
    Et le mouvement retourné est de type retrait
    Et le statut du mouvement retourné est en_attente
    Et le solde de l'utilisateur 1001 est 35.5

  Scénario: Le dépôt direct n'est pas permis
    Soit des portefeuilles existants
    Quand je crée un mouvement de type depot de 50.0 pour l'utilisateur 1002
    Alors le code de retour est 400
    Et le code d'erreur est "DONNEES_INVALIDES"
    Et le solde de l'utilisateur 1002 est 0.0

  Scénario: Retrait supérieur au solde
    Soit des portefeuilles existants
    Quand je crée un mouvement de type retrait de 100.0 pour l'utilisateur 1001
    Alors le code de retour est 409
    Et le code d'erreur est "SOLDE_INSUFFISANT"
    Et le solde de l'utilisateur 1001 est 55.5

  Scénario: Montant invalide
    Soit des portefeuilles existants
    Quand je crée un mouvement de type retrait de 0.0 pour l'utilisateur 1001
    Alors le code de retour est 400
    Et le code d'erreur est "DONNEES_INVALIDES"

  Scénario: Type de mouvement non permis à un membre
    Soit des portefeuilles existants
    Quand je crée un mouvement de type vente_creditee de 20.0 pour l'utilisateur 1001
    Alors le code de retour est 400
    Et le code d'erreur est "DONNEES_INVALIDES"

  Scénario: Créer un mouvement pour un utilisateur inexistant
    Soit des portefeuilles existants
    Quand je crée un mouvement de type retrait de 20.0 pour l'utilisateur 9999
    Alors le code de retour est 404
    Et le code d'erreur est "PORTEFEUILLE_INTROUVABLE"