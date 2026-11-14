import copy
 
from pytest_bdd import given, when, then, parsers
 
from app.AccèsAuxDonnées.DonnéesMémoire.quartiers import quartiers
from tests.DonnéesTest.donnéesQuartiers import QUARTIERS_TEST

 
@given("des quartiers existants")
def quartiersExistants():
    quartiers[:] = copy.deepcopy(QUARTIERS_TEST)
 
 
@given("aucun quartier existant")
def aucunQuartier():
    quartiers.clear()

 
@when("je consulte les quartiers", target_fixture="réponse")
def consulterQuartiers(client):
    return client.get("/quartiers")
 
 
@when(parsers.parse('je consulte les quartiers de l\'arrondissement "{arrondissement}"'), target_fixture="réponse")
def consulterQuartiersParArrondissement(client, arrondissement):
    return client.get("/quartiers", params={"arrondissement": arrondissement})
 
 
@when(parsers.parse('je recherche les quartiers avec "{texte}"'), target_fixture="réponse")
def rechercherQuartiers(client, texte):
    return client.get("/quartiers", params={"recherche": texte})
 
 
@when(parsers.parse("je consulte le quartier {id_quartier:d}"), target_fixture="réponse")
def consulterUnQuartier(client, id_quartier):
    return client.get(f"/quartiers/{id_quartier}")
 
 
@then(parsers.parse("la liste contient {nombre:d} quartiers"))
def verifierNombreQuartiers(réponse, nombre):
    assert len(réponse.json()) == nombre
 
 
@then(parsers.parse("la liste contient les quartiers {identifiants}"))
def verifierIdentifiantsQuartiers(réponse, identifiants):
    attendus = {int(i) for i in identifiants.split(",")}
    assert {q["id"] for q in réponse.json()} == attendus
 
 
@then("chaque quartier contient son identifiant, son nom et son arrondissement")
def verifierContenuQuartiers(réponse):
    for quartier in réponse.json():
        for champ in ["id", "nom", "arrondissement"]:
            assert champ in quartier

 
@when(parsers.parse('je crée le quartier "{nom}" dans l\'arrondissement "{arrondissement}"'), target_fixture="réponse")
def creerQuartier(client, nom, arrondissement):
    return client.post("/quartiers", json={"nom": nom, "arrondissement": arrondissement})
 
 
@when(parsers.parse('je crée un quartier sans nom dans l\'arrondissement "{arrondissement}"'), target_fixture="réponse")
def creerQuartierSansNom(client, arrondissement):
    return client.post("/quartiers", json={"arrondissement": arrondissement})
 
 
@when(parsers.parse('je crée le quartier "{nom}" sans arrondissement'), target_fixture="réponse")
def creerQuartierSansArrondissement(client, nom):
    return client.post("/quartiers", json={"nom": nom})
 
 
@when(parsers.parse('je crée un quartier avec un nom vide dans l\'arrondissement "{arrondissement}"'), target_fixture="réponse")
def creerQuartierNomVide(client, arrondissement):
    return client.post("/quartiers", json={"nom": "", "arrondissement": arrondissement})
 
 
@then(parsers.parse("le quartier créé a l'identifiant {id_quartier:d}"))
def verifierIdentifiantQuartierCréé(réponse, id_quartier):
    assert réponse.json()["id"] == id_quartier
 
 
@then(parsers.parse("il y a {nombre:d} quartiers enregistrés"))
def verifierNombreQuartiersEnregistrés(nombre):
    assert len(quartiers) == nombre

 
@when(parsers.parse('je renomme le quartier {id_quartier:d} en "{nom}"'), target_fixture="réponse")
def renommerQuartier(client, id_quartier, nom):
    return client.patch(f"/quartiers/{id_quartier}", json={"nom": nom})
 
 
@when(parsers.parse('je change l\'arrondissement du quartier {id_quartier:d} pour "{arrondissement}"'), target_fixture="réponse")
def changerArrondissement(client, id_quartier, arrondissement):
    return client.patch(f"/quartiers/{id_quartier}", json={"arrondissement": arrondissement})
 
 
@when(parsers.parse("je modifie le quartier {id_quartier:d} avec un nom vide"), target_fixture="réponse")
def modifierQuartierNomVide(client, id_quartier):
    return client.patch(f"/quartiers/{id_quartier}", json={"nom": ""})
 
 
@then(parsers.parse('le quartier retourné s\'appelle "{nom}" dans l\'arrondissement "{arrondissement}"'))
def verifierQuartierRetourné(réponse, nom, arrondissement):
    quartier = réponse.json()
    assert quartier["nom"] == nom
    assert quartier["arrondissement"] == arrondissement
 
 
@then(parsers.parse('le quartier {id_quartier:d} s\'appelle "{nom}" dans l\'arrondissement "{arrondissement}"'))
def verifierQuartierEnregistré(id_quartier, nom, arrondissement):
    quartier = next(q for q in quartiers if q["id"] == id_quartier)
    assert quartier["nom"] == nom
    assert quartier["arrondissement"] == arrondissement
 
 
@when(parsers.parse("je supprime le quartier {id_quartier:d}"), target_fixture="réponse")
def supprimerQuartier(client, id_quartier):
    return client.delete(f"/quartiers/{id_quartier}")
 
 
@then(parsers.parse("le quartier {id_quartier:d} n'existe plus"))
def verifierQuartierSupprimé(id_quartier):
    assert all(q["id"] != id_quartier for q in quartiers)

 
@then(parsers.parse('le code d\'erreur du quartier est "{code}"'))
def verifierCodeErreurQuartier(réponse, code):
    corps = réponse.json()
    assert corps["code"] == code
    assert corps["message"]