from app.AccèsAuxDonnées.DonnéesMémoire.registre import enregistrer

# Les liens vers d'autres collections restent de simples nombres (ici quartierId).
utilisateurs = enregistrer("utilisateurs", [
    {
        "id": 1001,
        "prenom": "Camille",
        "nom": "Tremblay",
        "courriel": "camille@example.com",
        "role": "membre",
        "telephone": "514-555-0101",
        "adresse": "123 rue Saint-Denis, Montréal",
        "bio": "Je vends mes vêtements d'hiver.",
        "photo": "https://example.com/camille.jpg",
        "quartierId": 2001,
        "soldePortefeuille": 25.0,
    },
    {
        "id": 1002,
        "prenom": "Mia",
        "nom": "Gagnon",
        "courriel": "mia@example.com",
        "role": "membre",
        "telephone": "514-555-0102",
        "adresse": "45 avenue du Parc, Montréal",
        "bio": "Passionnée de mode vintage.",
        "photo": "https://example.com/mia.jpg",
        "quartierId": 2001,
        "soldePortefeuille": 0.0,
    },
    {
        "id": 1003,
        "prenom": "Emilio",
        "nom": "Roy",
        "courriel": "emilio@example.com",
        "role": "moderateur",
        "telephone": None,
        "adresse": None,
        "bio": None,
        "photo": None,
        "quartierId": 2002,
        "soldePortefeuille": 0.0,
    },
])
