from typing import Optional

from pydantic import BaseModel, Field


class UtilisateurModification(BaseModel):
    prenom: Optional[str] = Field(default=None, min_length=1)
    nom: Optional[str] = Field(default=None, min_length=1)
    courriel: Optional[str] = Field(default=None, min_length=3)
    telephone: Optional[str] = None
    adresse: Optional[str] = None
    bio: Optional[str] = None
    photo: Optional[str] = None
    quartierId: Optional[int] = None
