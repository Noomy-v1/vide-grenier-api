from app.AccèsAuxDonnées.DonnéesMémoire.registre import enregistrer

quartiers = enregistrer("quartiers", [
    {
         "id": 2001,
         "nom": "Mile-End",
         "arrondissement": "Le Plateau Mont-Royal",
    },
    {   "id": 2002,
        "nom": "Rosemont",
        "arrondissement": "Rosemont-La Petite Patrie",
    },
    {
        "id": 2003,
        "nom": "Villeray",
        "arrondissement": "Villeray-Saint-Michel-Parc-Extension"
    }
])