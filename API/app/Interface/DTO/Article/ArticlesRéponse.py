
from typing import Literal

from pydantic import BaseModel, Field


class CategorieArticleRéponse(BaseModel):
    id: int
    nom: str
    description: str | None = None


class QuartierArticleRéponse(BaseModel):
    id: int
    nom: str
    arrondissement: str


class ArticlesRéponse(BaseModel):
    id: int
    nom: str
    description: str
    marque: str
    etat: str
    couleur: str
    taille: str
    genre: str
    prix: float = Field(ge=0)
    photos: list[str]
    statut: Literal["disponible", "vendu", "retire", "suspendu"]

    categorie: CategorieArticleRéponse | None = None
    quartier: QuartierArticleRéponse | None = None
    vendeurId: int | None = None
    modesLivraisonOfferts: list[Literal["ramassage", "livraison"]] | None = None
