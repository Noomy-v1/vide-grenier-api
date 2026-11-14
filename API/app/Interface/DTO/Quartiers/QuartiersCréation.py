from pydantic import BaseModel, Field 

class QuartierCréation(BaseModel):
    nom: str = Field(min_length=1)
    arrondissement: str = Field(min_length=1)