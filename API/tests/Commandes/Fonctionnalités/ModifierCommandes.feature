# language: fr
Fonctionnalité: Modifier une commande

  Scénario: Payer une commande en attente
    Soit des commandes existantes
    Quand je passe la commande 5003 au statut "payee"
    Alors le code de retour est 200
    Et la commande retournée a le statut "payee"
    Et les autres propriétés de la commande 5003 sont inchangées
    Et la commande 5003 a maintenant le statut "payee"

  Scénario: Annuler une commande en attente
    Soit des commandes existantes
    Quand je passe la commande 5003 au statut "annulee"
    Alors le code de retour est 200
    Et la commande retournée a le statut "annulee"
    Et les autres propriétés de la commande 5003 sont inchangées
    Et la commande 5003 a maintenant le statut "annulee"

  Scénario: Payer une commande déjà payée
    Soit des commandes existantes
    Quand je passe la commande 5001 au statut "payee"
    Alors le code de retour est 409
    Et le code d'erreur de la commande est "CHANGEMENT_STATUT_IMPOSSIBLE"
    Et la commande 5001 a maintenant le statut "payee"

  Scénario: Annuler une commande déjà payée
    Soit des commandes existantes
    Quand je passe la commande 5001 au statut "annulee"
    Alors le code de retour est 409
    Et le code d'erreur de la commande est "CHANGEMENT_STATUT_IMPOSSIBLE"
    Et la commande 5001 a maintenant le statut "payee"

  Scénario: Payer une commande annulée
    Soit des commandes existantes
    Quand je passe la commande 5004 au statut "payee"
    Alors le code de retour est 409
    Et le code d'erreur de la commande est "CHANGEMENT_STATUT_IMPOSSIBLE"
    Et la commande 5004 a maintenant le statut "annulee"

  Scénario: Modifier une commande avec un statut invalide
    Soit des commandes existantes
    Quand je passe la commande 5003 au statut "livree"
    Alors le code de retour est 400
    Et le code d'erreur de la commande est "STATUT_INVALIDE"
    Et la commande 5003 a maintenant le statut "en_attente"

  Scénario: Remettre une commande en attente
    Soit des commandes existantes
    Quand je passe la commande 5003 au statut "en_attente"
    Alors le code de retour est 400
    Et le code d'erreur de la commande est "STATUT_INVALIDE"

  Scénario: Modifier une commande inexistante
    Soit des commandes existantes
    Quand je passe la commande 5999 au statut "payee"
    Alors le code de retour est 404
    Et le code d'erreur de la commande est "COMMANDE_INTROUVABLE"

