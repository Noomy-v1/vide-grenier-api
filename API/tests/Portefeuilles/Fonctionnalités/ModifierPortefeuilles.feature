# language: fr
Fonctionnalité: Corriger un mouvement de portefeuille

  Scénario: Corriger le montant d'une vente
    Soit des portefeuilles existants
    Quand je corrige le montant du mouvement 7001 de l'utilisateur 1001 à 120.0
    Alors le code de retour est 200
    Et le montant du mouvement retourné est 120.0
    Et le solde de l'utilisateur 1001 est 75.5

  Scénario: Corriger le montant d'un achat
    Soit des portefeuilles existants
    Quand je corrige le montant du mouvement 7002 de l'utilisateur 1001 à 40.0
    Alors le code de retour est 200
    Et le montant du mouvement retourné est 40.0
    Et le solde de l'utilisateur 1001 est 45.5

  Scénario: Corriger un mouvement inexistant
    Soit des portefeuilles existants
    Quand je corrige le montant du mouvement 9999 de l'utilisateur 1001 à 10.0
    Alors le code de retour est 404
    Et le code d'erreur est "MOUVEMENT_INTROUVABLE"

  Scénario: Corriger le mouvement d'un autre utilisateur
    Soit des portefeuilles existants
    Quand je corrige le montant du mouvement 7001 de l'utilisateur 1002 à 10.0
    Alors le code de retour est 404
    Et le code d'erreur est "MOUVEMENT_INTROUVABLE"

  Scénario: Montant de correction invalide
    Soit des portefeuilles existants
    Quand je corrige le montant du mouvement 7001 de l'utilisateur 1001 à -5.0
    Alors le code de retour est 400
    Et le code d'erreur est "DONNEES_INVALIDES"
    Et le solde de l'utilisateur 1001 est 55.5

  Scénario: Correction qui rendrait le solde négatif
    Soit des portefeuilles existants
    Quand je corrige le montant du mouvement 7002 de l'utilisateur 1001 à 100.0
    Alors le code de retour est 400
    Et le code d'erreur est "SOLDE_NEGATIF"
    Et le solde de l'utilisateur 1001 est 55.5