import copy

from pytest_bdd import given, when, then, parsers

from app.AccèsAuxDonnées.DonnéesMémoire.portefeuilles import portefeuilles
from tests.DonnéesTest.donnéesPortefeuilles import PORTEFEUILLES_TEST


@given("des portefeuilles existants")
def portefeuillesExistants():
    portefeuilles[:] = copy.deepcopy(PORTEFEUILLES_TEST)


@when(parsers.parse("je consulte le portefeuille de l'utilisateur {id_utilisateur:d}"), target_fixture="réponse")
def consulterPortefeuille(client, id_utilisateur):
    return client.get(f"/utilisateurs/{id_utilisateur}/portefeuille")


@then(parsers.parse("le solde du portefeuille est {solde:f}"))
def verifierSolde(réponse, solde):
    assert réponse.json()["solde"] == solde


@then(parsers.parse("le portefeuille contient {nombre:d} mouvements"))
def verifierNombreMouvements(réponse, nombre):
    assert len(réponse.json()["mouvements"]) == nombre


@then(parsers.parse('le code d\'erreur est "{code}"'))
def verifierCodeErreur(réponse, code):
    assert réponse.json()["code"] == code

@then("le solde est égal aux crédits moins les débits des mouvements")
def verifierCohérenceSolde(réponse):
    données = réponse.json()
    crédits = sum(m["montant"] for m in données["mouvements"] if m["type"] in ("vente_creditee",))
    débits = sum(m["montant"] for m in données["mouvements"] if m["type"] in ("achat_debite", "retrait"))
    assert données["solde"] == crédits - débits

@when(parsers.parse("je consulte les mouvements de l'utilisateur {id_utilisateur:d}"), target_fixture="réponse")
def consulterMouvements(client, id_utilisateur):
    return client.get(f"/utilisateurs/{id_utilisateur}/portefeuille/mouvements")


@when(parsers.parse("je consulte les mouvements de l'utilisateur {id_utilisateur:d} de type {type_mouvement}"), target_fixture="réponse")
def consulterMouvementsParType(client, id_utilisateur, type_mouvement):
    return client.get(f"/utilisateurs/{id_utilisateur}/portefeuille/mouvements", params={"type": type_mouvement})


@then(parsers.parse("la liste des mouvements contient {nombre:d} éléments"))
def verifierNombreDansListe(réponse, nombre):
    assert len(réponse.json()) == nombre


@then(parsers.parse("le premier mouvement est le numéro {id_mouvement:d}"))
def verifierPremierMouvement(réponse, id_mouvement):
    assert réponse.json()[0]["id"] == id_mouvement


@then(parsers.parse("tous les mouvements sont de type {type_mouvement}"))
def verifierTypeMouvements(réponse, type_mouvement):
    assert all(m["type"] == type_mouvement for m in réponse.json())


@when(parsers.parse("je crée un mouvement de type {type_mouvement} de {montant:f} pour l'utilisateur {id_utilisateur:d}"), target_fixture="réponse")
def créerMouvement(client, type_mouvement, montant, id_utilisateur):
    return client.post(
        f"/utilisateurs/{id_utilisateur}/portefeuille/mouvements",
        json={"type": type_mouvement, "montant": montant},
    )


@then(parsers.parse("le mouvement retourné est de type {type_mouvement}"))
def verifierTypeMouvementRetourné(réponse, type_mouvement):
    assert réponse.json()["type"] == type_mouvement


@then(parsers.parse("le statut du mouvement retourné est {statut}"))
def verifierStatutMouvementRetourné(réponse, statut):
    assert réponse.json()["statut"] == statut


@then(parsers.parse("le solde de l'utilisateur {id_utilisateur:d} est {solde:f}"))
def verifierSoldeUtilisateur(client, id_utilisateur, solde):
    assert client.get(f"/utilisateurs/{id_utilisateur}/portefeuille").json()["solde"] == solde

@when(parsers.parse("je corrige le montant du mouvement {id_mouvement:d} de l'utilisateur {id_utilisateur:d} à {montant:f}"), target_fixture="réponse")
def corrigerMouvement(client, id_mouvement, id_utilisateur, montant):
    return client.patch(
        f"/utilisateurs/{id_utilisateur}/portefeuille/mouvements/{id_mouvement}",
        json={"montant": montant},
    )


@then(parsers.parse("le montant du mouvement retourné est {montant:f}"))
def verifierMontantMouvementRetourné(réponse, montant):
    assert réponse.json()["montant"] == montant

@given(parsers.parse("l'utilisateur {id_utilisateur:d} a demandé un retrait de {montant:f}"))
def retraitDemandé(client, id_utilisateur, montant):
    réponse = client.post(
        f"/utilisateurs/{id_utilisateur}/portefeuille/mouvements",
        json={"type": "retrait", "montant": montant},
    )
    assert réponse.status_code == 201


@when(parsers.parse("j'annule le mouvement {id_mouvement:d} de l'utilisateur {id_utilisateur:d}"), target_fixture="réponse")
def annulerMouvement(client, id_mouvement, id_utilisateur):
    return client.delete(f"/utilisateurs/{id_utilisateur}/portefeuille/mouvements/{id_mouvement}")


@then(parsers.parse("le mouvement {id_mouvement:d} n'existe plus pour l'utilisateur {id_utilisateur:d}"))
def verifierMouvementSupprimé(client, id_mouvement, id_utilisateur):
    mouvements = client.get(f"/utilisateurs/{id_utilisateur}/portefeuille/mouvements").json()
    assert all(m["id"] != id_mouvement for m in mouvements)


@then(parsers.parse("le mouvement {id_mouvement:d} existe toujours pour l'utilisateur {id_utilisateur:d}"))
def verifierMouvementPrésent(client, id_mouvement, id_utilisateur):
    mouvements = client.get(f"/utilisateurs/{id_utilisateur}/portefeuille/mouvements").json()
    assert any(m["id"] == id_mouvement for m in mouvements)