from pydantic import BaseModel


class CommandeModification(BaseModel):
    statut: str | None = None
