from pydantic import BaseModel 

class QuartierReponse(BaseModel):
    id:int
    nom:str
    arrondissement:str
