# language: fr
Fonctionnalité: Consulter ses mouvements

  Scénario: Consulter tous les mouvements, du plus récent au plus ancien
    Soit des portefeuilles existants
    Quand je consulte les mouvements de l'utilisateur 1001
    Alors le code de retour est 200
    Et la liste des mouvements contient 3 éléments
    Et le premier mouvement est le numéro 7003

  Scénario: Consulter les mouvements d'un portefeuille vide
    Soit des portefeuilles existants
    Quand je consulte les mouvements de l'utilisateur 1002
    Alors le code de retour est 200
    Et la liste des mouvements contient 0 éléments

  Scénario: Filtrer les mouvements par type
    Soit des portefeuilles existants
    Quand je consulte les mouvements de l'utilisateur 1001 de type retrait
    Alors le code de retour est 200
    Et la liste des mouvements contient 1 éléments
    Et tous les mouvements sont de type retrait

  Scénario: Filtrer avec un type invalide
    Soit des portefeuilles existants
    Quand je consulte les mouvements de l'utilisateur 1001 de type cadeau
    Alors le code de retour est 400
    Et le code d'erreur est "TYPE_INVALIDE"

  Scénario: Consulter les mouvements d'un utilisateur inexistant
    Soit des portefeuilles existants
    Quand je consulte les mouvements de l'utilisateur 9999
    Alors le code de retour est 404
    Et le code d'erreur est "PORTEFEUILLE_INTROUVABLE"