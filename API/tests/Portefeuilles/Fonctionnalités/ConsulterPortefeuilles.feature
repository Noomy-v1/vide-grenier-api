# language: fr
Fonctionnalité: Consulter son portefeuille

    Scénario: Consulter le portefeuille d'un utilisateur
    Soit des portefeuilles existants
    Quand je consulte le portefeuille de l'utilisateur 1001
    Alors le code de retour est 200
    Et le solde du portefeuille est 55.5
    Et le portefeuille contient 3 mouvements

  Scénario: Le solde correspond aux crédits moins les débits
    Soit des portefeuilles existants
    Quand je consulte le portefeuille de l'utilisateur 1001
    Alors le solde est égal aux crédits moins les débits des mouvements
    
  Scénario: Consulter un portefeuille sans mouvement
    Soit des portefeuilles existants
    Quand je consulte le portefeuille de l'utilisateur 1002
    Alors le code de retour est 200
    Et le solde du portefeuille est 0.0
    Et le portefeuille contient 0 mouvements

  Scénario: Consulter le portefeuille d'un utilisateur inexistant
    Soit des portefeuilles existants
    Quand je consulte le portefeuille de l'utilisateur 9999
    Alors le code de retour est 404
    Et le code d'erreur est "PORTEFEUILLE_INTROUVABLE"