from pydantic import BaseModel


class CatégoriesRéponse(BaseModel):
    id: int
    nom: str
    description: str | None = None