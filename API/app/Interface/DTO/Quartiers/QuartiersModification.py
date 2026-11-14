from typing import Optional

from pydantic import BaseModel, Field

class QuartierModification(BaseModel):
    nom: Optional[str] = Field(default=None, min_length=1)
    arrondissement: Optional[str] = Field(default=None, min_length=1)
