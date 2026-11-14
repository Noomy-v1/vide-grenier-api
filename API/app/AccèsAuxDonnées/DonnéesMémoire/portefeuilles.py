from app.AccèsAuxDonnées.DonnéesMémoire.registre import enregistrer

portefeuilles = enregistrer("portefeuilles", [
    {
        "utilisateurId": 1001,
        "solde": 55.5,
        "mouvements": [
            {
                "id": 7001,
                "utilisateurId": 1001,
                "commandeId": 5001,
                "type": "vente_creditee",
                "montant": 100.0,
                "date": "2026-10-05T12:00:00Z",
                "statut": "traite",
            },
            {
                "id": 7002,
                "utilisateurId": 1001,
                "commandeId": 5002,
                "type": "achat_debite",
                "montant": 30.0,
                "date": "2026-10-08T15:00:00Z",
                "statut": "traite",
            },
            {
                "id": 7003,
                "utilisateurId": 1001,
                "commandeId": None,
                "type": "retrait",
                "montant": 14.5,
                "date": "2026-10-10T09:30:00Z",
                "statut": "traite",
            },
        ],
    },
])