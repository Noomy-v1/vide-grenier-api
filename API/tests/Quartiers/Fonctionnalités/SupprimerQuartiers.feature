# language: fr
Fonctionnalité: Supprimer un quartier

  Scénario: Supprimer un quartier
    Soit des quartiers existants
    Quand je supprime le quartier 2004
    Alors le code de retour est 204
    Et le quartier 2004 n'existe plus
    Et il y a 3 quartiers enregistrés

  Scénario: Supprimer un quartier inexistant
    Soit des quartiers existants
    Quand je supprime le quartier 2999
    Alors le code de retour est 404
    Et le code d'erreur du quartier est "QUARTIER_INTROUVABLE"
    Et il y a 4 quartiers enregistrés
