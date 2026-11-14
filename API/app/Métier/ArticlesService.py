from typing import Literal

from app.AccèsAuxDonnées.DonnéesMémoire.articles import articles
from app.AccèsAuxDonnées.DonnéesMémoire.utilisateurs import utilisateurs
from app.AccèsAuxDonnées.DonnéesMémoire.categories import categories
from app.AccèsAuxDonnées.DonnéesMémoire.quartiers import quartiers
from app.Métier.Exceptions.ExceptionsMétier import (
    DonnéeInvalideException,
    RessourceIntrouvableException,
)


class ArticlesService:
    def consulterArticles(
        self,
        couleur: str | None = None,
        marque: str | None = None,
        taille: str | None = None,
        genre: str | None = None,
        categorieId: int | None = None,
        quartierId: int | None = None,
        tri: Literal["prix_asc", "prix_desc"] | None = None,
    ):
        resultat = [
            article for article in articles
            if article["statut"] == "disponible"
        ]

        for champ, valeur in (
            ("couleur", couleur),
            ("marque", marque),
            ("taille", taille),
            ("genre", genre),
        ):
            if valeur is not None:
                resultat = [
                    article for article in resultat
                    if article[champ].lower() == valeur.lower()
                ]

        if categorieId is not None:
            resultat = [
                article for article in resultat
                if article.get("categorie") is not None
                and article["categorie"]["id"] == categorieId
            ]

        if quartierId is not None:
            resultat = [
                article for article in resultat
                if article.get("quartier") is not None
                and article["quartier"]["id"] == quartierId
            ]

        if tri == "prix_asc":
            resultat = sorted(resultat, key=lambda article: article["prix"])
        elif tri == "prix_desc":
            resultat = sorted(
                resultat,
                key=lambda article: article["prix"],
                reverse=True,
            )

        return resultat

    def consulterArticle(self, articleId: int):
        article = next(
            (article for article in articles if article["id"] == articleId),
            None,
        )

        if article is None:
            raise RessourceIntrouvableException(
                code="ARTICLE_INTROUVABLE",
                message="Article introuvable.",
            )

        return article

    def _consulterCategorie(self, categorieId: int):
        categorie = next(
            (categorie for categorie in categories if categorie["id"] == categorieId),
            None,
        )

        if categorie is None:
            raise RessourceIntrouvableException(
                code="CATEGORIE_INTROUVABLE",
                message="Catégorie introuvable.",
            )

        return categorie

    def _consulterQuartier(self, quartierId: int):
        quartier = next(
            (quartier for quartier in quartiers if quartier["id"] == quartierId),
            None,
        )

        if quartier is None:
            raise RessourceIntrouvableException(
                code="QUARTIER_INTROUVABLE",
                message="Quartier introuvable.",
            )

        return quartier

    def creerArticle(self, donnees: dict):
        categorie = self._consulterCategorie(donnees["categorieId"])
        quartier = self._consulterQuartier(donnees["quartierId"])

        nouvel_id = max(
            (article["id"] for article in articles),
            default=4000,
        ) + 1

        article = {
            **donnees,
            "id": nouvel_id,
            "statut": "disponible",
            "categorie": categorie.copy(),
            "quartier": quartier.copy(),
        }

        article.pop("categorieId", None)
        article.pop("quartierId", None)

        articles.append(article)
        return article

    def modifierArticle(self, articleId: int, changements: dict):
        article = self.consulterArticle(articleId)

        if any(valeur is None for valeur in changements.values()):
            raise DonnéeInvalideException(
                code="DONNEES_INVALIDES",
                message="Les champs modifiés ne peuvent pas être nuls.",
            )

        changements = changements.copy()

        if "categorieId" in changements:
            categorie = self._consulterCategorie(changements.pop("categorieId"))
            changements["categorie"] = categorie.copy()

        if "quartierId" in changements:
            quartier = self._consulterQuartier(changements.pop("quartierId"))
            changements["quartier"] = quartier.copy()

        article.update(changements)
        return article

    def retirerArticle(self, articleId: int):
        article = self.consulterArticle(articleId)
        articles.remove(article)

    def consulterArticlesUtilisateur(self, utilisateurId: int):
        utilisateur = next(
            (utilisateur for utilisateur in utilisateurs
             if utilisateur["id"] == utilisateurId),
            None,
        )

        if utilisateur is None:
            raise RessourceIntrouvableException(
                code="UTILISATEUR_INTROUVABLE",
                message="Utilisateur introuvable.",
            )

        return [
            article for article in articles
            if article["vendeurId"] == utilisateurId
            and article["statut"] == "disponible"
        ]
