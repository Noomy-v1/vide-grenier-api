import copy

from pytest_bdd import given, when, then, parsers

from app.AccèsAuxDonnées.DonnéesMémoire.utilisateurs import utilisateurs
from tests.DonnéesTest.donnéesUtilisateurs import UTILISATEURS_TEST


# ---------- Contexte ----------

@given("des utilisateurs existants")
def utilisateursExistants():
    utilisateurs[:] = copy.deepcopy(UTILISATEURS_TEST)


@given("aucun utilisateur existant")
def aucunUtilisateur():
    utilisateurs.clear()


# ---------- Consulter ----------

@when("je consulte la liste des utilisateurs", target_fixture="réponse")
def consulterUtilisateurs(client):
    return client.get("/utilisateurs")


@when(parsers.parse("je consulte les utilisateurs du quartier {quartier:d}"), target_fixture="réponse")
def consulterUtilisateursParQuartier(client, quartier):
    return client.get("/utilisateurs", params={"quartierId": quartier})


@when(parsers.parse('je filtre les utilisateurs par le rôle "{rôle}"'), target_fixture="réponse")
def filtrerUtilisateursParRôle(client, rôle):
    return client.get("/utilisateurs", params={"role": rôle})


@when(parsers.parse('je recherche les utilisateurs avec le texte "{texte}"'), target_fixture="réponse")
def rechercherUtilisateurs(client, texte):
    return client.get("/utilisateurs", params={"recherche": texte})


@when(parsers.parse("je consulte l'utilisateur {id_utilisateur:d}"), target_fixture="réponse")
def consulterUnUtilisateur(client, id_utilisateur):
    return client.get(f"/utilisateurs/{id_utilisateur}")


@then(parsers.parse("la liste contient {nombre:d} utilisateurs"))
def verifierNombreUtilisateurs(réponse, nombre):
    assert len(réponse.json()) == nombre


@then(parsers.parse('tous les utilisateurs retournés ont le rôle "{rôle}"'))
def verifierRôleUtilisateurs(réponse, rôle):
    assert all(u["role"] == rôle for u in réponse.json())


@then(parsers.parse("l'utilisateur retourné a l'identifiant {id_utilisateur:d}"))
def verifierIdentifiantUtilisateur(réponse, id_utilisateur):
    assert réponse.json()["id"] == id_utilisateur


@then(parsers.parse('l\'utilisateur retourné a le prénom "{prénom}"'))
def verifierPrénomRetourné(réponse, prénom):
    assert réponse.json()["prenom"] == prénom


# ---------- Créer ----------

@when(
    parsers.parse('je crée un utilisateur avec le prénom "{prénom}", le nom "{nom}" et le courriel "{courriel}"'),
    target_fixture="réponse",
)
def créerUtilisateur(client, prénom, nom, courriel):
    return client.post("/utilisateurs", json={"prenom": prénom, "nom": nom, "courriel": courriel})


@then(parsers.parse('l\'utilisateur retourné a le rôle "{rôle}"'))
def verifierRôleRetourné(réponse, rôle):
    assert réponse.json()["role"] == rôle


@then(parsers.parse("les utilisateurs contiennent {nombre:d} éléments"))
def verifierNombreApresChangement(client, nombre):
    assert len(client.get("/utilisateurs").json()) == nombre


@then(parsers.parse('le code d\'erreur est "{code}"'))
def verifierCodeErreurUtilisateur(réponse, code):
    assert réponse.json()["code"] == code


# ---------- Retirer ----------

@when(parsers.parse("je retire l'utilisateur {id_utilisateur:d}"), target_fixture="réponse")
def retirerUtilisateur(client, id_utilisateur):
    return client.delete(f"/utilisateurs/{id_utilisateur}")


@then(parsers.parse("l'utilisateur {id_utilisateur:d} n'est plus accessible"))
def verifierUtilisateurRetiré(client, id_utilisateur):
    assert client.get(f"/utilisateurs/{id_utilisateur}").status_code == 404


# ---------- Remplacer ----------

@when(
    parsers.parse('je remplace l\'utilisateur {id_utilisateur:d} par le prénom "{prénom}", le nom "{nom}" et le courriel "{courriel}"'),
    target_fixture="réponse",
)
def remplacerUtilisateur(client, id_utilisateur, prénom, nom, courriel):
    return client.put(
        f"/utilisateurs/{id_utilisateur}",
        json={"prenom": prénom, "nom": nom, "courriel": courriel},
    )


@when(
    parsers.parse("je remplace l'utilisateur {id_chemin:d} avec un corps portant l'identifiant {id_corps:d}"),
    target_fixture="réponse",
)
def remplacerUtilisateurIdentifiantDifférent(client, id_chemin, id_corps):
    return client.put(
        f"/utilisateurs/{id_chemin}",
        json={"id": id_corps, "prenom": "Test", "nom": "Test", "courriel": "test@example.com"},
    )


@then(parsers.parse('l\'utilisateur {id_utilisateur:d} a le prénom "{prénom}"'))
def verifierPrénomUtilisateur(client, id_utilisateur, prénom):
    utilisateur = client.get(f"/utilisateurs/{id_utilisateur}").json()
    assert utilisateur["prenom"] == prénom


@then(parsers.parse('l\'utilisateur {id_utilisateur:d} a le rôle "{rôle}"'))
def verifierRôleUtilisateur(client, id_utilisateur, rôle):
    utilisateur = client.get(f"/utilisateurs/{id_utilisateur}").json()
    assert utilisateur["role"] == rôle


# ---------- Modifier (PATCH) ----------

@when(
    parsers.parse('je modifie la bio de l\'utilisateur {id_utilisateur:d} pour "{bio}"'),
    target_fixture="réponse",
)
def modifierBio(client, id_utilisateur, bio):
    return client.patch(f"/utilisateurs/{id_utilisateur}", json={"bio": bio})


@when(
    parsers.parse('je modifie le courriel de l\'utilisateur {id_utilisateur:d} pour "{courriel}"'),
    target_fixture="réponse",
)
def modifierCourriel(client, id_utilisateur, courriel):
    return client.patch(f"/utilisateurs/{id_utilisateur}", json={"courriel": courriel})


@then(parsers.parse('l\'utilisateur {id_utilisateur:d} a la bio "{bio}"'))
def verifierBio(client, id_utilisateur, bio):
    utilisateur = client.get(f"/utilisateurs/{id_utilisateur}").json()
    assert utilisateur["bio"] == bio


@then(parsers.parse('l\'utilisateur {id_utilisateur:d} garde le prénom "{prénom}"'))
def verifierPrénomInchangé(client, id_utilisateur, prénom):
    utilisateur = client.get(f"/utilisateurs/{id_utilisateur}").json()
    assert utilisateur["prenom"] == prénom
