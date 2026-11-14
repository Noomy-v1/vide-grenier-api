from datetime import datetime
from typing import Literal

from pydantic import BaseModel

class ArticleCommandeReponse(BaseModel):
    id: int
    nom: str
    description: str
    marque: str
    etat: str
    couleur: str
    taille: str
    genre: str
    prix: float
    photos: list[str]
    vendeurId: int | None = None
    modesLivraisonOfferts: list[Literal["ramassage", "livraison"]] | None = None
    statut: Literal["disponible", "vendu", "retire", "suspendu"]


class CommandeReponse(BaseModel):
    id: int
    article: ArticleCommandeReponse
    acheteurId: int
    vendeurId: int
    dateCreation: datetime
    statut: Literal["en_attente", "payee", "annulee"]
    modeLivraison: Literal["ramassage", "livraison"]
    prixArticle: float
    fraisLivraison: float
    total: float
    # mouvementsPortefeuille est facultatif dans le contrat : ajouté avec la collection Portefeuilles.
