from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, AnyUrl


class ArticleCréation(BaseModel):
    model_config = ConfigDict(extra="forbid")

    nom: str = Field(min_length=1)
    description: str = Field(min_length=1)
    marque: str = Field(min_length=1)
    etat: str = Field(min_length=1)
    couleur: str = Field(min_length=1)
    taille: str = Field(min_length=1)
    genre: str = Field(min_length=1)
    prix: float = Field(ge=0)
    photos: list[AnyUrl] = Field(min_length=1)
    categorieId: int = Field(gt=0)
    quartierId: int = Field(gt=0)
    modesLivraisonOfferts: list[
        Literal["ramassage", "livraison"]
    ] = Field(min_length=1)
