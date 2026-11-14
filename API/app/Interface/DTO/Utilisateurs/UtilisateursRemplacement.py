from typing import Optional

from pydantic import BaseModel, Field


class UtilisateurRemplacement(BaseModel):
    id: Optional[int] = None  # s'il est fourni, il doit être égal à celui du chemin
    prenom: str = Field(min_length=1)
    nom: str = Field(min_length=1)
    courriel: str = Field(min_length=3)
    telephone: Optional[str] = None
    adresse: Optional[str] = None
    bio: Optional[str] = None
    photo: Optional[str] = None
    quartierId: Optional[int] = None
