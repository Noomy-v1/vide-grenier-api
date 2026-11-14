from pydantic import BaseModel, Field, model_validator


class CatégoriesModification(BaseModel):
    nom: str | None = Field(
    default=None,
    min_length=1,
    max_length=100,
    strict=True,
    )
    description: str | None = Field(default=None, strict=True)

    @model_validator(mode="before")
    @classmethod
    def refuserChampsNuls(cls, donnees):
        if isinstance(donnees, dict):
            for champ in ("nom", "description"):
                if champ in donnees and donnees[champ] is None:
                    raise ValueError(
                        f"Le champ {champ} ne peut pas être nul."
                    )
        return donnees