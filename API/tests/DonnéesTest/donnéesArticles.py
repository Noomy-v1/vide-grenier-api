
ARTICLES_TEST = [
    {
        "id": 4002,
        "nom": "Bottes en cuir",
        "description": "Bottes en cuir peu portées",
        "marque": "Aldo",
        "etat": "Très bon état",
        "couleur": "Brun",
        "taille": "38",
        "genre": "Femme",
        "prix": 60.0,
        "photos": ["https://example.com/bottes_cuir.jpg"],
        "categorie": {"id": 3002, "nom": "Chaussures"},
        "quartier": {
            "id": 2002,
            "nom": "Plateau-Mont-Royal",
            "arrondissement": "Le Plateau-Mont-Royal"
        },
        "vendeurId": 1002,
        "modesLivraisonOfferts": ["ramassage"],
        "statut": "disponible"
    },
    {
        "id": 4001,
        "nom": "Manteau d'hiver",
        "description": "Manteau d'hiver en bon état",
        "marque": "Zara",
        "etat": "Bon état",
        "couleur": "Noir",
        "taille": "M",
        "genre": "Femme",
        "prix": 45.0,
        "photos": ["https://example.com/manteau_hiver.jpg"],
        "categorie": {"id": 3001, "nom": "Manteaux"},
        "quartier": {
            "id": 2001,
            "nom": "Rosemont",
            "arrondissement": "Rosemont–La Petite-Patrie"
        },
        "vendeurId": 1001,
        "modesLivraisonOfferts": ["ramassage", "livraison"],
        "statut": "disponible"
    }
]


ARTICLE_CREATION_TEST = {
    "nom": "Veste en jean",
    "description": "Veste en jean en très bon état",
    "marque": "Levi's",
    "etat": "Très bon état",
    "couleur": "Bleu",
    "taille": "M",
    "genre": "Femme",
    "prix": 35.0,
    "photos": ["https://example.com/veste_jean.jpg"],
    "categorieId": 3001,
    "quartierId": 2001,
    "modesLivraisonOfferts": ["ramassage", "livraison"]
}
