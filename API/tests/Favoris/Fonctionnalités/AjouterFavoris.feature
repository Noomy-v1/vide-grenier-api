# language: fr
Fonctionnalité: Ajouter un favori

  Scénario: Ajouter un article aux favoris
    Soit des favoris existants
    Quand j'ajoute l'article 4003 à mes favoris
    Alors le code de retour est 201
    Et le favori retourné concerne l'article 4003
    Et mes favoris contiennent 3 éléments

  Scénario: Ajouter un article déjà en favoris
    Soit des favoris existants
    Quand j'ajoute l'article 4001 à mes favoris
    Alors le code de retour est 409
    Et le code d'erreur est "FAVORI_EXISTANT"
    Et mes favoris contiennent 2 éléments

  Scénario: Ajouter un article inexistant
    Soit des favoris existants
    Quand j'ajoute l'article 9999 à mes favoris
    Alors le code de retour est 404
    Et le code d'erreur est "ARTICLE_INTROUVABLE"
    Et mes favoris contiennent 2 éléments