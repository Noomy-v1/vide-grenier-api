from typing import Literal, Optional

from pydantic import BaseModel


class UtilisateurRéponse(BaseModel):
    id: int
    prenom: str
    nom: str
    courriel: str
    role: Literal["membre", "moderateur"]
    telephone: Optional[str] = None
    adresse: Optional[str] = None
    bio: Optional[str] = None
    photo: Optional[str] = None
    quartierId: Optional[int] = None
    soldePortefeuille: float = 0.0
