# language: fr
Fonctionnalité: Modifier un quartier

  Scénario: Corriger le nom d'un quartier
    Soit des quartiers existants
    Quand je renomme le quartier 2001 en "Mile End"
    Alors le code de retour est 200
    Et le quartier retourné s'appelle "Mile End" dans l'arrondissement "Le Plateau Mont-Royal"
    Et le quartier 2001 s'appelle "Mile End" dans l'arrondissement "Le Plateau Mont-Royal"

  Scénario: Corriger l'arrondissement d'un quartier
    Soit des quartiers existants
    Quand je change l'arrondissement du quartier 2003 pour "Villeray–Saint-Michel–Parc-Extension"
    Alors le code de retour est 200
    Et le quartier 2003 s'appelle "Villeray" dans l'arrondissement "Villeray–Saint-Michel–Parc-Extension"

  Scénario: Modifier un quartier inexistant
    Soit des quartiers existants
    Quand je renomme le quartier 2999 en "Verdun"
    Alors le code de retour est 404
    Et le code d'erreur du quartier est "QUARTIER_INTROUVABLE"

  Scénario: Renommer un quartier avec le nom d'un autre quartier
    Soit des quartiers existants
    Quand je renomme le quartier 2001 en "Rosemont"
    Alors le code de retour est 409
    Et le code d'erreur du quartier est "QUARTIER_EXISTANT"
    Et le quartier 2001 s'appelle "Mile-End" dans l'arrondissement "Le Plateau Mont-Royal"

  Scénario: Modifier un quartier avec un nom vide
    Soit des quartiers existants
    Quand je modifie le quartier 2001 avec un nom vide
    Alors le code de retour est 400
    Et le quartier 2001 s'appelle "Mile-End" dans l'arrondissement "Le Plateau Mont-Royal"
