import os
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from app.AccèsAuxDonnées.connexion import obtenir_connexion


NOM_BD_TEST = "vide_grenier_test"

FICHIER_DONNEES = (
    Path(__file__).resolve().parent.parent
    / "docker"
    / "bd"
    / "vide_grenier.lmd"
)

TABLES = [
    "mouvement_portefeuille",
    "favori",
    "commande",
    "article",
    "utilisateur",
    "categorie",
    "quartier",
]


@pytest.fixture
def client():
    from app.main import app

    with TestClient(app) as client_test:
        yield client_test


@pytest.fixture(autouse=True)
def réinitialiser_données():
    if os.getenv("BD_NOM") != NOM_BD_TEST:
        pytest.fail(
            "Sécurité : les tests doivent utiliser "
            "exclusivement la base vide_grenier_test."
        )

    if not FICHIER_DONNEES.is_file():
        pytest.fail(
            f"Fichier de données introuvable : {FICHIER_DONNEES}"
        )

    connexion = obtenir_connexion()

    try:
        with connexion.cursor() as curseur:
            curseur.execute("SELECT DATABASE()")
            nom_bd = curseur.fetchone()["DATABASE()"]

            if nom_bd != NOM_BD_TEST:
                pytest.fail(
                    "Sécurité : connexion à une base "
                    "autre que vide_grenier_test."
                )

            curseur.execute("SET FOREIGN_KEY_CHECKS = 0")

            try:
                for table in TABLES:
                    curseur.execute(f"TRUNCATE TABLE `{table}`")
            finally:
                curseur.execute("SET FOREIGN_KEY_CHECKS = 1")

            sql = FICHIER_DONNEES.read_text(encoding="utf-8")

            for instruction in sql.split(";"):
                instruction = instruction.strip()

                if instruction:
                    curseur.execute(instruction)

        connexion.commit()

    finally:
        connexion.close()

    yield
