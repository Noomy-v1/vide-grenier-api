from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, HttpUrl


class ArticleModification(BaseModel):
    model_config = ConfigDict(extra="forbid")

    nom: str | None = Field(default=None, min_length=1)
    description: str | None = Field(default=None, min_length=1)
    marque: str | None = Field(default=None, min_length=1)
    etat: str | None = Field(default=None, min_length=1)
    couleur: str | None = Field(default=None, min_length=1)
    taille: str | None = Field(default=None, min_length=1)
    genre: str | None = Field(default=None, min_length=1)
    prix: float | None = Field(default=None, ge=0)
    photos: list[HttpUrl] | None = Field(default=None, min_length=1)
    categorieId: int | None = Field(default=None, gt=0)
    quartierId: int | None = Field(default=None, gt=0)
    modesLivraisonOfferts: list[
        Literal["ramassage", "livraison"]
    ] | None = Field(default=None, min_length=1)
