# language: fr
Fonctionnalité: Annuler un retrait de portefeuille

  Scénario: Annuler un retrait en attente
    Soit des portefeuilles existants
    Et l'utilisateur 1001 a demandé un retrait de 20.0
    Quand j'annule le mouvement 7004 de l'utilisateur 1001
    Alors le code de retour est 204
    Et le solde de l'utilisateur 1001 est 55.5
    Et le mouvement 7004 n'existe plus pour l'utilisateur 1001

  Scénario: Retrait déjà traité
    Soit des portefeuilles existants
    Quand j'annule le mouvement 7003 de l'utilisateur 1001
    Alors le code de retour est 409
    Et le code d'erreur est "MOUVEMENT_NON_ANNULABLE"
    Et le solde de l'utilisateur 1001 est 55.5
    Et le mouvement 7003 existe toujours pour l'utilisateur 1001

  Scénario: Un mouvement qui n'est pas un retrait
    Soit des portefeuilles existants
    Quand j'annule le mouvement 7001 de l'utilisateur 1001
    Alors le code de retour est 409
    Et le code d'erreur est "MOUVEMENT_NON_ANNULABLE"
    Et le mouvement 7001 existe toujours pour l'utilisateur 1001

  Scénario: Mouvement inexistant
    Soit des portefeuilles existants
    Quand j'annule le mouvement 9999 de l'utilisateur 1001
    Alors le code de retour est 404
    Et le code d'erreur est "MOUVEMENT_INTROUVABLE"

  Scénario: Mouvement d'un autre utilisateur
    Soit des portefeuilles existants
    Quand j'annule le mouvement 7001 de l'utilisateur 1002
    Alors le code de retour est 404
    Et le code d'erreur est "MOUVEMENT_INTROUVABLE"
    Et le mouvement 7001 existe toujours pour l'utilisateur 1001

  Scénario: Utilisateur sans portefeuille
    Soit des portefeuilles existants
    Quand j'annule le mouvement 7003 de l'utilisateur 9999
    Alors le code de retour est 404
    Et le code d'erreur est "MOUVEMENT_INTROUVABLE"