from app.AccèsAuxDonnées.DonnéesMémoire.registre import enregistrer


categories = enregistrer("categories", [
    {
        "id": 3001,
        "nom": "Manteaux",
        "description": "Manteaux et vestes",
    },
    {
        "id": 3002,
        "nom": "Chaussures",
        "description": "Bottes et chaussures",
    },
])