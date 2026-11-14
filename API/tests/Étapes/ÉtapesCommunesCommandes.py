import copy

from pytest_bdd import given, when, then, parsers

from app.AccèsAuxDonnées.DonnéesMémoire.commandes import commandes
from tests.DonnéesTest.donnéesCommandes import COMMANDES_TEST


@given("des commandes existantes")
def commandesExistantes():
    commandes[:] = copy.deepcopy(COMMANDES_TEST)


@given("aucune commande existante")
def aucuneCommande():
    commandes.clear()


@when("je consulte les commandes", target_fixture="réponse")
def consulterCommandes(client):
    return client.get("/commandes")


@when(parsers.parse('je consulte les commandes au statut "{statut}"'), target_fixture="réponse")
def consulterCommandesParStatut(client, statut):
    return client.get("/commandes", params={"statut": statut})

@when(parsers.parse("je consulte la commande {id_commande:d}"), target_fixture="réponse")
def consulterUneCommande(client, id_commande):
    return client.get(f"/commandes/{id_commande}")

@then(parsers.parse("la commande retournée correspond à la commande {id_commande:d}"))
def verifierCommandeRetournée(réponse, id_commande):
    assert réponse.json()["id"] == id_commande

@then(parsers.parse("la liste contient {nombre:d} commandes"))
def verifierNombreCommandes(réponse, nombre):
    assert len(réponse.json()) == nombre

@then(parsers.parse("la liste contient les commandes {identifiants}"))
def verifierIdentifiantsCommandes(réponse, identifiants):
    attendus = {int(i) for i in identifiants.split(",")}
    assert {c["id"] for c in réponse.json()} == attendus

@then("chaque commande contient l'article, la date, le statut, le mode de livraison et le total")
def verifierContenuCommandes(réponse):
    for commande in réponse.json():
        for champ in ["id", "article", "acheteurId", "vendeurId", "dateCreation",
                      "statut", "modeLivraison", "prixArticle", "fraisLivraison", "total"]:
            assert champ in commande


@then(parsers.parse('chaque commande a le statut "{statut}"'))
def verifierStatutCommandes(réponse, statut):
    assert all(c["statut"] == statut for c in réponse.json())


@then(parsers.parse('le code d\'erreur de la commande est "{code}"'))
def verifierCodeErreurCommande(réponse, code):
    assert réponse.json()["code"] == code

@when(parsers.parse('je passe la commande {id_commande:d} au statut "{statut}"'), target_fixture="réponse")
def modifierStatutCommande(client, id_commande, statut):
    return client.patch(f"/commandes/{id_commande}", json={"statut": statut})


@then(parsers.parse('la commande retournée a le statut "{statut}"'))
def verifierStatutCommandeRetournée(réponse, statut):
    assert réponse.json()["statut"] == statut


@then(parsers.parse("les autres propriétés de la commande {id_commande:d} sont inchangées"))
def verifierProprietesInchangees(réponse, id_commande):
    originale = next(c for c in COMMANDES_TEST if c["id"] == id_commande)
    retournée = réponse.json()
    for champ in ["id", "acheteurId", "vendeurId", "modeLivraison", "prixArticle", "fraisLivraison", "total"]:
        assert retournée[champ] == originale[champ], champ
    assert retournée["article"]["id"] == originale["article"]["id"]


@then(parsers.parse('la commande {id_commande:d} a maintenant le statut "{statut}"'))
def verifierStatutEnregistré(id_commande, statut):
    commande = next(c for c in commandes if c["id"] == id_commande)
    assert commande["statut"] == statut

@when(parsers.parse('je commande l\'article {id_article:d} avec le mode "{mode}"'), target_fixture="réponse")
def creerCommande(client, id_article, mode):
    return client.post("/commandes", json={"articleId": id_article, "modeLivraison": mode})


@when(parsers.parse("je commande l'article {id_article:d} sans mode de livraison"), target_fixture="réponse")
def creerCommandeSansMode(client, id_article):
    return client.post("/commandes", json={"articleId": id_article})


@when(parsers.parse('je commande sans identifiant d\'article avec le mode "{mode}"'), target_fixture="réponse")
def creerCommandeSansArticle(client, mode):
    return client.post("/commandes", json={"modeLivraison": mode})

@when(parsers.parse('je commande avec l\'identifiant d\'article "{id_article}" et le mode "{mode}"'), target_fixture="réponse")
def creerCommandeIdentifiantNonNumérique(client, id_article, mode):
    return client.post("/commandes", json={"articleId": id_article, "modeLivraison": mode})

@then(parsers.parse('la commande créée a le statut "{statut}"'))
def verifierStatutCommandeCréée(réponse, statut):
    assert réponse.json()["statut"] == statut


@then(parsers.parse("la commande créée a l'identifiant {id_commande:d}"))
def verifierIdentifiantCommandeCréée(réponse, id_commande):
    assert réponse.json()["id"] == id_commande


@then(parsers.parse("la commande créée concerne l'article {id_article:d} du vendeur {id_vendeur:d}"))
def verifierArticleCommandeCréée(réponse, id_article, id_vendeur):
    commande = réponse.json()
    assert commande["article"]["id"] == id_article
    assert commande["vendeurId"] == id_vendeur


@then(parsers.parse("la commande créée coûte {prix:g} $ plus {frais:g} $ de livraison, pour un total de {total:g} $"))
def verifierMontantsCommandeCréée(réponse, prix, frais, total):
    commande = réponse.json()
    assert commande["prixArticle"] == prix
    assert commande["fraisLivraison"] == frais
    assert commande["total"] == total


@then(parsers.parse("il y a {nombre:d} commandes enregistrées"))
def verifierNombreCommandesEnregistrées(nombre):
    assert len(commandes) == nombre

