# language: fr
Fonctionnalité: Consulter les commandes

  Scénario: Consulter la liste des commandes
    Soit des commandes existantes
    Quand je consulte les commandes
    Alors le code de retour est 200
    Et la liste contient 4 commandes
    Et chaque commande contient l'article, la date, le statut, le mode de livraison et le total

  Scénario: Consulter les commandes quand il n'y en a aucune
    Soit aucune commande existante
    Quand je consulte les commandes
    Alors le code de retour est 200
    Et la liste contient 0 commandes

  Scénario: Filtrer les commandes par statut
    Soit des commandes existantes
    Quand je consulte les commandes au statut "payee"
    Alors le code de retour est 200
    Et la liste contient les commandes 5001,5002
    Et chaque commande a le statut "payee"

  Scénario: Filtrer les commandes avec un statut invalide
    Soit des commandes existantes
    Quand je consulte les commandes au statut "livree"
    Alors le code de retour est 400
    Et le code d'erreur de la commande est "STATUT_INVALIDE"

Scénario: Consulter une commande
    Soit des commandes existantes
    Quand je consulte la commande 5002
    Alors le code de retour est 200
    Et la commande retournée correspond à la commande 5002

  Scénario: Consulter une commande inexistante
    Soit des commandes existantes
    Quand je consulte la commande 5999
    Alors le code de retour est 404
    Et le code d'erreur de la commande est "COMMANDE_INTROUVABLE"