import copy

from pytest_bdd import given, when, then, parsers

from app.AccèsAuxDonnées.DonnéesMémoire.favoris import favoris
from tests.DonnéesTest.donnéesFavoris import FAVORIS_TEST

@given("des favoris existants")
def favorisExistants():
    favoris[:] = copy.deepcopy(FAVORIS_TEST)

@given("aucun favori existant")
def aucunFavori():
    favoris.clear()

@when("je consulte mes favoris", target_fixture="réponse")
def consulterFavoris(client):
    return client.get("/favoris")

@then(parsers.parse("la liste contient {nombre:d} favoris"))
def verifierNombreFavoris(réponse, nombre):
    assert len(réponse.json()) == nombre

@then("chaque favori contient l'identifiant et les informations de base de l'article")
def verifierContenuFavoris(réponse):
    for favori in réponse.json():
        assert "id" in favori
        for champ in ["id", "nom", "prix", "photo", "statut"]:
            assert champ in favori["article"]

@when(parsers.parse("j'ajoute l'article {id_article:d} à mes favoris"), target_fixture="réponse")
def ajouterFavori(client, id_article):
    return client.post("/favoris", json={"articleId": id_article})


@then(parsers.parse("le favori retourné concerne l'article {id_article:d}"))
def verifierArticleDuFavori(réponse, id_article):
    assert réponse.json()["article"]["id"] == id_article


@then(parsers.parse("mes favoris contiennent {nombre:d} éléments"))
def verifierFavorisApresAjout(client, nombre):
    assert len(client.get("/favoris").json()) == nombre


@then(parsers.parse('le code d\'erreur est "{code}"'))
def verifierCodeErreur(réponse, code):
    assert réponse.json()["code"] == code



@when(parsers.parse("j'active la notification du favori {id_favori:d}"), target_fixture="réponse")
def activerNotification(client, id_favori):
    return client.patch(f"/favoris/{id_favori}", json={"notificationBaissePrix": True})


@when(parsers.parse("je désactive la notification du favori {id_favori:d}"), target_fixture="réponse")
def désactiverNotification(client, id_favori):
    return client.patch(f"/favoris/{id_favori}", json={"notificationBaissePrix": False})


@then(parsers.parse("le favori {id_favori:d} a la notification {état}"))
def verifierNotification(client, id_favori, état):
    liste = client.get("/favoris").json()
    favori = next(f for f in liste if f["id"] == id_favori)
    assert favori["notificationBaissePrix"] == (état == "activée")


@when(parsers.parse("je supprime le favori {id_favori:d}"), target_fixture="réponse")
def supprimerFavori(client, id_favori):
    return client.delete(f"/favoris/{id_favori}")