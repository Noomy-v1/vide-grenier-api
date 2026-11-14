from typing import Optional

from pydantic import BaseModel, Field


class UtilisateurCréation(BaseModel):
    prenom: str = Field(min_length=1)
    nom: str = Field(min_length=1)
    courriel: str = Field(min_length=3)
    telephone: Optional[str] = None
    adresse: Optional[str] = None
    bio: Optional[str] = None
    photo: Optional[str] = None
    quartierId: Optional[int] = None