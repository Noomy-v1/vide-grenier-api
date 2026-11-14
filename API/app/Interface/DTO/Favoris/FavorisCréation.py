from pydantic import BaseModel, Field


class FavoriCréation(BaseModel):
    articleId: int = Field(gt=0)
    notificationBaissePrix: bool = False