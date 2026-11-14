from typing import Literal

from fastapi import APIRouter

from app.Interface.DTO.Article.ArticlesRéponse import ArticlesRéponse
from app.Interface.DTO.Article.ArticleCréation import ArticleCréation
from app.Interface.DTO.Article.ArticleModification import ArticleModification
from app.Métier.ArticlesService import ArticlesService


routeur = APIRouter()

routeur_articles = APIRouter(prefix="/articles", tags=["Articles"])

routeur_utilisateurs_articles = APIRouter(
    prefix="/utilisateurs",
    tags=["Articles"]
)

service = ArticlesService()


@routeur_articles.get("", response_model=list[ArticlesRéponse])
def consulter_articles(
    couleur: str | None = None,
    marque: str | None = None,
    taille: str | None = None,
    genre: str | None = None,
    categorieId: int | None = None,
    quartierId: int | None = None,
    tri: Literal["prix_asc", "prix_desc"] | None = None
):
    return service.consulterArticles(
        couleur=couleur,
        marque=marque,
        taille=taille,
        genre=genre,
        categorieId=categorieId,
        quartierId=quartierId,
        tri=tri
    )


@routeur_articles.post("", response_model=ArticlesRéponse, status_code=201)
def publier_article(nouvel_article: ArticleCréation):
    return service.creerArticle(
        nouvel_article.model_dump(mode="json")
    )


@routeur_articles.get("/{articleId}", response_model=ArticlesRéponse)
def consulter_article_par_id(articleId: int):
    return service.consulterArticle(articleId)


@routeur_articles.delete("/{articleId}", status_code=204)
def supprimer_article(articleId: int):
    service.retirerArticle(articleId)


@routeur_articles.patch("/{articleId}", response_model=ArticlesRéponse)
def modifier_article(articleId: int, modification: ArticleModification):
    return service.modifierArticle(
        articleId,
        modification.model_dump(
            mode="json",
            exclude_unset=True
        )
    )


@routeur_utilisateurs_articles.get(
    "/{utilisateurId}/articles",
    response_model=list[ArticlesRéponse]
)
def consulter_articles_utilisateur(utilisateurId: int):
    return service.consulterArticlesUtilisateur(utilisateurId)


routeur.include_router(routeur_utilisateurs_articles)
routeur.include_router(routeur_articles)
