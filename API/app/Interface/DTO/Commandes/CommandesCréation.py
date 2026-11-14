from pydantic import BaseModel


class CommandeCréation(BaseModel):
    articleId: int | str | None = None
    modeLivraison: str | None = None

