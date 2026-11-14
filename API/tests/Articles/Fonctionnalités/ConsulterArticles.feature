# language: fr
Fonctionnalité: Consulter les articles

  Scénario: Consulter la liste des articles
    Soit des articles existants
    Quand je consulte les articles
    Alors le code de retour est 200
    Et la liste contient 2 articles
    Et chaque article contient les informations obligatoires

  Scénario: Consulter les articles quand il n'y en a aucun
    Soit aucun article existant
    Quand je consulte les articles
    Alors le code de retour est 200
    Et la liste contient 0 articles

  Scénario: Filtrer les articles par couleur
    Soit des articles existants
    Quand je consulte les articles de couleur Noir
    Alors le code de retour est 200
    Et la liste contient 1 articles

  Scénario: Filtrer les articles par marque
    Soit des articles existants
    Quand je consulte les articles de marque Zara
    Alors le code de retour est 200
    Et la liste contient 1 articles

  Scénario: Filtrer les articles par taille
    Soit des articles existants
    Quand je consulte les articles de taille M
    Alors le code de retour est 200
    Et la liste contient 1 articles

  Scénario: Filtrer les articles par genre
    Soit des articles existants
    Quand je consulte les articles de genre Homme
    Alors le code de retour est 200
    Et la liste contient 0 articles

  Scénario: Filtrer les articles par catégorie
    Soit des articles existants
    Quand je consulte les articles de catégorie 3001
    Alors le code de retour est 200
    Et la liste contient 1 articles

  Scénario: Filtrer les articles par quartier
    Soit des articles existants
    Quand je consulte les articles du quartier 2001
    Alors le code de retour est 200
    Et la liste contient 1 articles

  Scénario: Trier les articles par prix croissant
    Soit des articles existants
    Quand je consulte les articles triés par prix croissant
    Alors le code de retour est 200
    Et les articles sont classés par prix croissant

  Scénario: Trier les articles par prix décroissant
    Soit des articles existants
    Quand je consulte les articles triés par prix décroissant
    Alors le code de retour est 200
    Et les articles sont classés par prix décroissant

  Scénario: Consulter un article existant
    Soit des articles existants
    Quand je consulte l'article 4001
    Alors le code de retour est 200
    Et l'article retourné possède l'identifiant 4001

  Scénario: Consulter un article inexistant
    Soit des articles existants
    Quand je consulte l'article 4999
    Alors le code de retour est 404


  Scénario: Consulter les articles d'un utilisateur existant
    Soit des articles existants
    Quand je consulte les articles de l'utilisateur 1001
    Alors le code de retour est 200
    Et la liste contient 1 articles
    Et chaque article appartient à l'utilisateur 1001


  Scénario: Consulter les articles d'un utilisateur sans article
    Soit des articles existants
    Quand je consulte les articles de l'utilisateur 1003
    Alors le code de retour est 200
    Et la liste contient 0 articles


  Scénario: Consulter les articles d'un utilisateur inexistant
    Soit des articles existants
    Quand je consulte les articles de l'utilisateur 9999
    Alors le code de retour est 404
