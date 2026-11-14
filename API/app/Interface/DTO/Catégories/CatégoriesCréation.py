from pydantic import BaseModel, Field, model_validator


class CatégoriesCréation(BaseModel):
    nom: str = Field(min_length=1, max_length=100, strict=True)
    description: str | None = Field(default=None, strict=True)


    @model_validator(mode="before")
    @classmethod
    def refuserDescriptionNulle(cls, donnees):
        if isinstance(donnees, dict):
            if "description" in donnees and donnees["description"] is None:
                raise ValueError(
                    "La description doit être une chaîne lorsqu'elle est fournie."
                )
        return donnees