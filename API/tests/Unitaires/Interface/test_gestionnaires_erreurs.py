"""Tests unitaires de la couche Interface : conversion des erreurs en {code, message} + code HTTP."""

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient
from pydantic import BaseModel

from app.Interface.gestionnaires_erreurs import enregistrer_gestionnaires
from app.Métier.Exceptions.ExceptionsMétier import AccèsInterditException, ConflitException, DonnéeInvalideException, RessourceIntrouvableException


class Corps(BaseModel):
    nombre: int


@pytest.fixture
def client_minimal():
    app = FastAPI()
    enregistrer_gestionnaires(app)

    @app.get("/invalide")
    def invalide():
        raise DonnéeInvalideException("Prix négatif.", code="PRIX_INVALIDE")

    @app.get("/interdit")
    def interdit():
        raise AccèsInterditException()

    @app.get("/introuvable")
    def introuvable():
        raise RessourceIntrouvableException("Article introuvable.", code="ARTICLE_INTROUVABLE")

    @app.get("/conflit")
    def conflit():
        raise ConflitException("Nom déjà utilisé.", code="NOM_EXISTANT")

    @app.post("/corps")
    def corps(données: Corps):
        return données

    @app.get("/entier/{valeur}")
    def entier(valeur: int):
        return valeur

    return TestClient(app)


@pytest.mark.parametrize(
    "chemin, statut, code",
    [
        ("/invalide", 400, "PRIX_INVALIDE"),
        ("/interdit", 403, "ACCES_INTERDIT"),
        ("/introuvable", 404, "ARTICLE_INTROUVABLE"),
        ("/conflit", 409, "NOM_EXISTANT"),
    ],
)
def test_exception_métier_convertie_en_http(client_minimal, chemin, statut, code):
    réponse = client_minimal.get(chemin)
    assert réponse.status_code == statut
    corps = réponse.json()
    assert set(corps) == {"code", "message"}
    assert corps["code"] == code


def test_validation_de_forme_donne_400_et_non_422(client_minimal):
    réponse = client_minimal.post("/corps", json={"nombre": "pas un entier"})
    assert réponse.status_code == 400
    assert set(réponse.json()) == {"code", "message"}


def test_paramètre_de_chemin_invalide_donne_400(client_minimal):
    réponse = client_minimal.get("/entier/abc")
    assert réponse.status_code == 400
    assert set(réponse.json()) == {"code", "message"}


def test_route_inconnue_au_format_uniforme(client_minimal):
    réponse = client_minimal.get("/n-existe-pas")
    assert réponse.status_code == 404
    assert set(réponse.json()) == {"code", "message"}


def test_erreur_imprévue_garde_le_format_uniforme():
    app = FastAPI()
    enregistrer_gestionnaires(app)

    @app.get("/panne")
    def panne():
        raise RuntimeError("bogue inattendu")

    réponse = TestClient(app, raise_server_exceptions=False).get("/panne")
    assert réponse.status_code == 500
    assert set(réponse.json()) == {"code", "message"}
    assert "bogue" not in réponse.json()["message"]
