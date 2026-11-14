# language: fr
Fonctionnalité: Créer un quartier

  Scénario: Créer un quartier avec des données valides
    Soit des quartiers existants
    Quand je crée le quartier "Verdun" dans l'arrondissement "Verdun"
    Alors le code de retour est 201
    Et le quartier créé a l'identifiant 2005
    Et le quartier retourné s'appelle "Verdun" dans l'arrondissement "Verdun"
    Et il y a 5 quartiers enregistrés

  Scénario: Créer le premier quartier
    Soit aucun quartier existant
    Quand je crée le quartier "Verdun" dans l'arrondissement "Verdun"
    Alors le code de retour est 201
    Et le quartier créé a l'identifiant 2001
    Et il y a 1 quartiers enregistrés

  Scénario: Créer un quartier qui existe déjà
    Soit des quartiers existants
    Quand je crée le quartier "mile-end" dans l'arrondissement "Le Plateau Mont-Royal"
    Alors le code de retour est 409
    Et le code d'erreur du quartier est "QUARTIER_EXISTANT"
    Et il y a 4 quartiers enregistrés

  Scénario: Créer un quartier sans nom
    Soit des quartiers existants
    Quand je crée un quartier sans nom dans l'arrondissement "Verdun"
    Alors le code de retour est 400
    Et il y a 4 quartiers enregistrés

  Scénario: Créer un quartier sans arrondissement
    Soit des quartiers existants
    Quand je crée le quartier "Verdun" sans arrondissement
    Alors le code de retour est 400
    Et il y a 4 quartiers enregistrés

  Scénario: Créer un quartier avec un nom vide
    Soit des quartiers existants
    Quand je crée un quartier avec un nom vide dans l'arrondissement "Verdun"
    Alors le code de retour est 400
    Et il y a 4 quartiers enregistrés
