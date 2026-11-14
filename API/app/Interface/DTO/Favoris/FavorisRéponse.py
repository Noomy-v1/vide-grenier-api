from datetime import datetime
from typing import Literal

from pydantic import BaseModel  # pyright: ignore[reportMissingImports]

class ArticleFavoriRéponse(BaseModel):
    id: int
    nom : str
    prix : float
    photo : str
    statut : Literal["disponible", "vendu", "retire", "suspendu"]

class FavoriRéponse(BaseModel):
    id: int
    article : ArticleFavoriRéponse
    notificationBaissePrix : bool
    dateAjout : datetime