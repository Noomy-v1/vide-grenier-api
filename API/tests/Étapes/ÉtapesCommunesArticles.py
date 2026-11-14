
import copy

from pytest_bdd import given, when, then, parsers

from app.AccèsAuxDonnées.DonnéesMémoire.articles import articles
from tests.DonnéesTest.donnéesArticles import ARTICLES_TEST, ARTICLE_CREATION_TEST


@given("des articles existants")
def articlesExistants():
    articles[:] = copy.deepcopy(ARTICLES_TEST)


@given("aucun article existant")
def aucunArticle():
    articles.clear()


@when("je consulte les articles", target_fixture="réponse")
def consulterArticles(client):
    return client.get("/articles")


@then(parsers.parse("la liste contient {nombre:d} articles"))
def verifierNombreArticles(réponse, nombre):
    assert len(réponse.json()) == nombre


@then("chaque article contient les informations obligatoires")
def verifierContenuArticles(réponse):
    champs = [
        "id", "nom", "description", "marque",
        "etat", "couleur", "taille", "genre",
        "prix", "photos", "statut"
    ]

    for article in réponse.json():
        for champ in champs:
            assert champ in article


@when(parsers.parse("je consulte les articles de couleur {couleur}"), target_fixture="réponse")
def consulterArticlesParCouleur(client, couleur):
    return client.get("/articles", params={"couleur": couleur})


@when(parsers.parse("je consulte les articles de marque {marque}"), target_fixture="réponse")
def consulterArticlesParMarque(client, marque):
    return client.get("/articles", params={"marque": marque})


@when(parsers.parse("je consulte les articles de taille {taille}"), target_fixture="réponse")
def consulterArticlesParTaille(client, taille):
    return client.get("/articles", params={"taille": taille})


@when(parsers.parse("je consulte les articles de genre {genre}"), target_fixture="réponse")
def consulterArticlesParGenre(client, genre):
    return client.get("/articles", params={"genre": genre})


@when(parsers.parse("je consulte les articles de catégorie {categorieId:d}"), target_fixture="réponse")
def consulterArticlesParCategorie(client, categorieId):
    return client.get("/articles", params={"categorieId": categorieId})


@when(parsers.parse("je consulte les articles du quartier {quartierId:d}"), target_fixture="réponse")
def consulterArticlesParQuartier(client, quartierId):
    return client.get("/articles", params={"quartierId": quartierId})


@when("je consulte les articles triés par prix croissant", target_fixture="réponse")
def consulterArticlesPrixCroissant(client):
    return client.get("/articles", params={"tri": "prix_asc"})


@then("les articles sont classés par prix croissant")
def verifierTriPrixCroissant(réponse):
    prix = [article["prix"] for article in réponse.json()]
    assert prix == sorted(prix)


@when("je consulte les articles triés par prix décroissant", target_fixture="réponse")
def consulterArticlesPrixDecroissant(client):
    return client.get("/articles", params={"tri": "prix_desc"})


@then("les articles sont classés par prix décroissant")
def verifierTriPrixDecroissant(réponse):
    prix = [article["prix"] for article in réponse.json()]
    assert prix == sorted(prix, reverse=True)


@when("je publie un article avec des données valides", target_fixture="réponse")
def publierArticleValide(client):
    return client.post("/articles", json=ARTICLE_CREATION_TEST)


@when("je publie un article avec un prix négatif", target_fixture="réponse")
def publierArticlePrixNegatif(client):
    donnees = copy.deepcopy(ARTICLE_CREATION_TEST)
    donnees["prix"] = -10
    return client.post("/articles", json=donnees)


@when("je publie un article sans nom", target_fixture="réponse")
def publierArticleSansNom(client):
    donnees = copy.deepcopy(ARTICLE_CREATION_TEST)
    donnees.pop("nom")
    return client.post("/articles", json=donnees)


@then("l'article créé contient les informations envoyées")
def verifierArticleCree(réponse):
    article = réponse.json()

    assert isinstance(article["id"], int)
    assert article["nom"] == ARTICLE_CREATION_TEST["nom"]
    assert article["description"] == ARTICLE_CREATION_TEST["description"]
    assert article["prix"] == ARTICLE_CREATION_TEST["prix"]
    assert article["statut"] == "disponible"


@when(parsers.parse("je consulte l'article {article_id:d}"), target_fixture="réponse")
def consulterArticleParId(client, article_id):
    return client.get(f"/articles/{article_id}")


@then(parsers.parse("l'article retourné possède l'identifiant {article_id:d}"))
def verifierIdentifiantArticle(réponse, article_id):
    assert réponse.json()["id"] == article_id


@when(parsers.parse("je modifie le prix de l'article {article_id:d} à {prix:d}"), target_fixture="réponse")
def modifierPrixArticle(client, article_id, prix):
    return client.patch(
        f"/articles/{article_id}",
        json={"prix": prix}
    )


@then(parsers.parse("le prix de l'article retourné est {prix:d}"))
def verifierPrixArticleModifie(réponse, prix):
    assert réponse.json()["prix"] == prix


@when(
    parsers.parse("je consulte les articles de l'utilisateur {utilisateurId:d}"),
    target_fixture="réponse"
)
def consulterArticlesUtilisateur(client, utilisateurId):
    return client.get(f"/utilisateurs/{utilisateurId}/articles")


@then(
    parsers.parse("chaque article appartient à l'utilisateur {utilisateurId:d}")
)
def verifierArticlesUtilisateur(réponse, utilisateurId):
    for article in réponse.json():
        assert article["vendeurId"] == utilisateurId


@when(
    parsers.parse("je supprime l'article {articleId:d}"),
    target_fixture="réponse"
)
def supprimerArticle(client, articleId):
    return client.delete(f"/articles/{articleId}")


@then("la réponse est vide")
def verifierReponseVide(réponse):
    assert réponse.content == b""


@then(parsers.parse("l'article {articleId:d} n'existe plus"))
def verifierArticleSupprime(articleId):
    assert not any(
        article["id"] == articleId
        for article in articles
    )
    

@then(parsers.parse("le code de retour est {code:d}"))
def verifierCodeRetour(réponse, code):
    assert réponse.status_code == code

