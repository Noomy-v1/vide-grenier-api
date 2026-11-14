# language: fr
Fonctionnalité: Consulter ses favoris

  Scénario: Consulter la liste de ses favoris
    Soit des favoris existants
    Quand je consulte mes favoris
    Alors le code de retour est 200
    Et la liste contient 2 favoris
    Et chaque favori contient l'identifiant et les informations de base de l'article

  Scénario: Consulter ses favoris quand il n'y en a aucun
    Soit aucun favori existant
    Quand je consulte mes favoris
    Alors le code de retour est 200
    Et la liste contient 0 favoris