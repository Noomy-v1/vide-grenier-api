# language: fr
Fonctionnalité: Consulter les quartiers

  Scénario: Consulter la liste des quartiers
    Soit des quartiers existants
    Quand je consulte les quartiers
    Alors le code de retour est 200
    Et la liste contient 4 quartiers
    Et chaque quartier contient son identifiant, son nom et son arrondissement

  Scénario: Consulter les quartiers quand il n'y en a aucun
    Soit aucun quartier existant
    Quand je consulte les quartiers
    Alors le code de retour est 200
    Et la liste contient 0 quartiers

  Scénario: Filtrer les quartiers par arrondissement
    Soit des quartiers existants
    Quand je consulte les quartiers de l'arrondissement "Rosemont-La Petite Patrie"
    Alors le code de retour est 200
    Et la liste contient les quartiers 2002,2004

  Scénario: Filtrer par un arrondissement sans quartier
    Soit des quartiers existants
    Quand je consulte les quartiers de l'arrondissement "Verdun"
    Alors le code de retour est 200
    Et la liste contient 0 quartiers

  Scénario: Rechercher un quartier par son nom
    Soit des quartiers existants
    Quand je recherche les quartiers avec "mile"
    Alors le code de retour est 200
    Et la liste contient les quartiers 2001

  Scénario: Consulter un quartier
    Soit des quartiers existants
    Quand je consulte le quartier 2003
    Alors le code de retour est 200
    Et le quartier retourné s'appelle "Villeray" dans l'arrondissement "Villeray-Saint-Michel-Parc-Extension"

  Scénario: Consulter un quartier inexistant
    Soit des quartiers existants
    Quand je consulte le quartier 2999
    Alors le code de retour est 404
    Et le code d'erreur du quartier est "QUARTIER_INTROUVABLE"
