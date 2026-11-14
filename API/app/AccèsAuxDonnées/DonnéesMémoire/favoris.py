from app.AccèsAuxDonnées.DonnéesMémoire.registre import enregistrer

favoris = enregistrer ("favoris", [
    {
        "id": 6001,
        "article" : {
            "id": 4001,
            "nom" : "Manteau d'hiver",
            "prix" : 45.0,
            "photo" : "https://example.com/manteau_hiver.jpg",
            "statut" : "disponible",
        },
        "notificationBaissePrix" : True,
        "dateAjout" : "2026-10-01T10:00:00Z",
    },
    {
        "id": 6002,
        "article" : {
            "id": 4002,
            "nom" : "Bottes en cuir",
            "prix" : 60.0,
            "photo" : "https://example.com/bottes_cuir.jpg",
            "statut" : "vendu",
        },
        "notificationBaissePrix" : False,
        "dateAjout" : "2026-10-02T10:00:00Z",
    },
])

# Articles connus, provisoire : à remplacer par la collection Articles (Lady) quand elle sera fusionnée.
articles_connus = [
    {"id": 4001, "nom": "Manteau d'hiver", "prix": 45.0, "photo": "https://exemple.com/photos/manteau.jpg", "statut": "disponible"},
    {"id": 4002, "nom": "Bottes en cuir", "prix": 60.0, "photo": "https://exemple.com/photos/bottes.jpg", "statut": "disponible"},
    {"id": 4003, "nom": "Écharpe en laine", "prix": 15.0, "photo": "https://exemple.com/photos/echarpe.jpg", "statut": "disponible"},
]