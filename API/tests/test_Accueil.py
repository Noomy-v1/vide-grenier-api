from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_accueil_répond_200():
    réponse = client.get("/")
    assert réponse.status_code == 200
    assert réponse.json() == {"message": "Bonjour, API Vide-grenier!"}
