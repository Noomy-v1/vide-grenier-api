# language: fr
Fonctionnalité: Créer une commande

  Scénario: Commander un article avec ramassage en personne
    Soit des commandes existantes
    Quand je commande l'article 4009 avec le mode "ramassage"
    Alors le code de retour est 201
    Et la commande créée a l'identifiant 5005
    Et la commande créée a le statut "en_attente"
    Et la commande créée concerne l'article 4009 du vendeur 1003
    Et la commande créée coûte 18 $ plus 0 $ de livraison, pour un total de 18 $
    Et il y a 5 commandes enregistrées

  Scénario: Commander un article avec livraison à domicile
    Soit des commandes existantes
    Quand je commande l'article 4008 avec le mode "livraison"
    Alors le code de retour est 201
    Et la commande créée a le statut "en_attente"
    Et la commande créée concerne l'article 4008 du vendeur 1002
    Et la commande créée coûte 120 $ plus 7 $ de livraison, pour un total de 127 $
    Et il y a 5 commandes enregistrées

  Scénario: Commander un article dont la commande précédente a été annulée
    Soit des commandes existantes
    Quand je commande l'article 4007 avec le mode "ramassage"
    Alors le code de retour est 201
    Et la commande créée a le statut "en_attente"

  Plan du scénario: Commander un article qui n'est pas disponible
  Soit des commandes existantes
  Quand je commande l'article <article> avec le mode "<mode>"
  Alors le code de retour est 409
  Et le code d'erreur de la commande est "ARTICLE_INDISPONIBLE"
  Et il y a 4 commandes enregistrées
  Exemples:
    | article | mode      |
    | 4004    | ramassage |
    | 4005    | livraison |

  Scénario: Commander un article inexistant
    Soit des commandes existantes
    Quand je commande l'article 4999 avec le mode "ramassage"
    Alors le code de retour est 404
    Et le code d'erreur de la commande est "ARTICLE_INTROUVABLE"
    Et il y a 4 commandes enregistrées

  Scénario: Commander sans identifiant d'article
    Soit des commandes existantes
    Quand je commande sans identifiant d'article avec le mode "ramassage"
    Alors le code de retour est 400
    Et le code d'erreur de la commande est "ARTICLE_ID_MANQUANT"
    Et il y a 4 commandes enregistrées

  Scénario: Commander sans mode de livraison
    Soit des commandes existantes
    Quand je commande l'article 4008 sans mode de livraison
    Alors le code de retour est 400
    Et le code d'erreur de la commande est "MODE_LIVRAISON_INVALIDE"
    Et il y a 4 commandes enregistrées

  Scénario: Commander avec un mode de livraison invalide
    Soit des commandes existantes
    Quand je commande l'article 4008 avec le mode "drone"
    Alors le code de retour est 400
    Et le code d'erreur de la commande est "MODE_LIVRAISON_INVALIDE"
    Et il y a 4 commandes enregistrées

  Scénario: Commander avec livraison un article offert seulement en ramassage
    Soit des commandes existantes
    Quand je commande l'article 4009 avec le mode "livraison"
    Alors le code de retour est 400
    Et le code d'erreur de la commande est "MODE_LIVRAISON_NON_OFFERT"
    Et il y a 4 commandes enregistrées
  
  Scénario: Commander avec un identifiant d'article qui n'est pas un nombre
    Soit des commandes existantes
    Quand je commande avec l'identifiant d'article "abc" et le mode "ramassage"
    Alors le code de retour est 400
    Et le code d'erreur de la commande est "ARTICLE_ID_INVALIDE"
    Et il y a 4 commandes enregistrées

