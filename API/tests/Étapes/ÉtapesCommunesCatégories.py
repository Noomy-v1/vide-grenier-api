import copy
import json

from pytest_bdd import given, when, then, parsers

from app.AccèsAuxDonnées.DonnéesMémoire.categories import categories
from tests.DonnéesTest.donnéesCatégories import CATEGORIES_TEST


@given(parsers.parse(
    "une catégorie existante avec l'identifiant {categorie_id:d}"
))
def categorieExistante(categorie_id):
    categorie = next(
        c for c in CATEGORIES_TEST if c["id"] == categorie_id
    )
    categories[:] = [copy.deepcopy(categorie)]


@given("aucune catégorie existante")
def aucuneCategorie():
    categories.clear()


@when("je demande la liste des catégories", target_fixture="réponse")
def consulterCategories(client):
    return client.get("/categories")


@then(parsers.parse(
    "le code de réponse pour les catégories est {code:d}"
))
def verifierCodeCategories(réponse, code):
    assert réponse.status_code == code


@then(parsers.parse(
    "la liste retournée contient la catégorie avec l'identifiant {categorie_id:d}"
))
def verifierCategoriePresente(réponse, categorie_id):
    assert any(
        c["id"] == categorie_id for c in réponse.json()
    )


@then(
    "chaque catégorie retournée contient son identifiant, son nom et sa description"
)
def verifierChampsCategories(réponse):
    for categorie in réponse.json():
        for champ in ("id", "nom", "description"):
            assert champ in categorie


@then("la liste des catégories retournée est vide")
def verifierListeVide(réponse):
    assert réponse.json() == []

@when(
    parsers.parse(
        "je demande la catégorie avec l'identifiant {categorie_id:d}"
    ),
    target_fixture="réponse",
)
def consulterCategorie(client, categorie_id):
    return client.get(f"/categories/{categorie_id}")


@then(parsers.parse(
    "la catégorie retournée correspond à celle avec l'identifiant {categorie_id:d}"
))
def verifierCategorieRetournee(réponse, categorie_id):
    categorie_attendue = next(
        c for c in CATEGORIES_TEST if c["id"] == categorie_id
    )
    assert réponse.json() == categorie_attendue    

@when(
    parsers.re(
        r'je crée une catégorie nommée "(?P<nom>[^"]*)" '
        r'avec la description "(?P<description>[^"]*)"'
    ),
    target_fixture="réponse",
)
def creerCategorie(client, nom, description):
    return client.post(
        "/categories",
        json={"nom": nom, "description": description},
    )  
@when(
    parsers.parse(
        'je crée une catégorie nommée "{nom}" sans description'
    ),
    target_fixture="réponse",
)
def creerCategorieSansDescription(client, nom):
    return client.post("/categories", json={"nom": nom})


@when("je crée une catégorie sans nom", target_fixture="réponse")
def creerCategorieSansNom(client):
    return client.post(
        "/categories",
        json={"description": "Description"},
    )
@then(parsers.parse(
    'la catégorie créée porte le nom "{nom}"'
))
def verifierNomCategorieCreee(réponse, nom):
    assert réponse.json()["nom"] == nom


@then(parsers.parse(
    'la catégorie créée a la description "{description}"'
))
def verifierDescriptionCategorieCreee(réponse, description):
    assert réponse.json()["description"] == description


@then("la catégorie créée possède un identifiant")
def verifierIdentifiantCategorieCreee(réponse):
    identifiant = réponse.json()["id"]
    assert type(identifiant) is int
    assert any(c["id"] == identifiant for c in categories)


@then(parsers.parse(
    "la liste des catégories contient {nombre:d} élément"
))
def verifierNombreCategories(client, nombre):
    resultat = client.get("/categories")
    assert resultat.status_code == 200
    assert len(resultat.json()) == nombre

@given("les catégories de test existantes")
def categoriesDeTestExistantes():
    categories[:] = copy.deepcopy(CATEGORIES_TEST)


@when(
    parsers.re(
        r"je modifie la catégorie (?P<categorie_id>\d+) "
        r"avec les données '(?P<donnees>.*)'"
    ),
    target_fixture="réponse",
)
def modifierCategorie(client, categorie_id, donnees):
    return client.patch(
        f"/categories/{categorie_id}",
        json=json.loads(donnees),
    )


@then(parsers.parse(
    'la catégorie {categorie_id:d} possède le nom "{nom}" '
    'et la description "{description}"'
))
def verifierCategorieApresModification(
    client, réponse, categorie_id, nom, description
):
    resultat = client.get(f"/categories/{categorie_id}")
    assert resultat.status_code == 200

    categorie_attendue = {
        "id": categorie_id,
        "nom": nom,
        "description": description,
    }
    assert resultat.json() == categorie_attendue

    if réponse.status_code == 200:
        assert réponse.json() == categorie_attendue

@then("la réponse d'erreur des catégories contient un code et un message")
def verifierFormatErreurCategories(réponse):
    erreur = réponse.json()

    assert isinstance(erreur, dict)
    assert isinstance(erreur.get("code"), str)
    assert isinstance(erreur.get("message"), str)

@when(
    "je crée une catégorie avec une description nulle",
    target_fixture="réponse",
)
def creerCategorieDescriptionNulle(client):
    return client.post(
        "/categories",
        json={"nom": "Accessoires", "description": None},
    )

@then("la description absente est omise dans les réponses des catégories")
def verifierDescriptionOmise(client, réponse):
    categorie = réponse.json()
    assert "description" not in categorie

    identifiant = categorie["id"]

    detail = client.get(f"/categories/{identifiant}")
    assert detail.status_code == 200
    assert "description" not in detail.json()

    liste = client.get("/categories")
    assert liste.status_code == 200
    categorie_liste = next(
        c for c in liste.json() if c["id"] == identifiant
    )
    assert "description" not in categorie_liste

    modification = client.patch(
        f"/categories/{identifiant}",
        json={"nom": "Accessoires modifiés"},
    )
    assert modification.status_code == 200
    assert "description" not in modification.json()

@when(
    parsers.parse(
        "je retire la catégorie avec l'identifiant {categorie_id:d}"
    ),
    target_fixture="réponse",
)
def retirerCategorie(client, categorie_id):
    return client.delete(f"/categories/{categorie_id}")


@then("la réponse de suppression de catégorie ne contient aucun corps")
def verifierSuppressionSansCorps(réponse):
    assert réponse.content == b""


@then(parsers.parse(
    "la catégorie avec l'identifiant {categorie_id:d} est introuvable"
))
def verifierCategorieIntrouvable(client, categorie_id):
    resultat = client.get(f"/categories/{categorie_id}")
    assert resultat.status_code == 404


@then(parsers.parse(
    "la catégorie avec l'identifiant {categorie_id:d} existe toujours"
))
def verifierCategorieToujoursPresente(client, categorie_id):
    resultat = client.get(f"/categories/{categorie_id}")
    assert resultat.status_code == 200

    categorie_attendue = next(
        c for c in CATEGORIES_TEST if c["id"] == categorie_id
    )
    assert resultat.json() == categorie_attendue