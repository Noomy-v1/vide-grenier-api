from datetime import datetime
from typing import Literal, Optional

from pydantic import BaseModel


class MouvementRéponse(BaseModel):
    id: int
    utilisateurId: Optional[int] = None
    commandeId: Optional[int] = None
    type: Literal["vente_creditee", "depot", "retrait", "achat_debite", "correction_moderateur"]
    montant: float
    date: datetime
    statut: Optional[Literal["en_attente", "traite"]] = None


class PortefeuilleRéponse(BaseModel):
    utilisateurId: int
    solde: float
    mouvements: list[MouvementRéponse] = []