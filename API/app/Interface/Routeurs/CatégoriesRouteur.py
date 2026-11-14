from fastapi import APIRouter, Response

from app.Interface.DTO.Catégories.CatégoriesCréation import CatégoriesCréation
from app.Interface.DTO.Catégories.CatégoriesModification import CatégoriesModification
from app.Interface.DTO.Catégories.CatégoriesRéponse import CatégoriesRéponse
from app.Métier.CatégoriesService import CatégoriesService


routeur = APIRouter(
    prefix="/categories",
    tags=["Categories"],
)
service = CatégoriesService()

@routeur.get(
    "",
    response_model=list[CatégoriesRéponse],
    response_model_exclude_none=True,
)
def consulterCategories():
    return service.consulterCategories()

@routeur.get(
    "/{categorieId}",
    response_model=CatégoriesRéponse,
    response_model_exclude_none=True,
    responses={
        404: {"description": "Catégorie introuvable"},
    },
)
def consulterCategorie(categorieId: int):
    return service.consulterCategorie(categorieId)

@routeur.post(
    "",
    response_model=CatégoriesRéponse,
    response_model_exclude_none=True,
    status_code=201,
    responses={
        400: {"description": "Données invalides"},
        409: {"description": "Nom déjà utilisé"},
    },
)   
def creerCategorie(creation: CatégoriesCréation):
    return service.creerCategorie(
        creation.nom,
        creation.description,
    )

@routeur.patch(
    "/{categorieId}",
    response_model=CatégoriesRéponse,
    response_model_exclude_none=True,
    responses={
        400: {"description": "Données invalides"},
        404: {"description": "Catégorie introuvable"},
        409: {"description": "Nom déjà utilisé"},
    },
)  
def modifierCategorie(
    categorieId: int,
    modification: CatégoriesModification,
):
    return service.modifierCategorie(
        categorieId,
        modification.model_dump(exclude_unset=True),
    )



@routeur.delete(
    "/{categorieId}",
    status_code=204,
    response_class=Response,
    responses={
        404: {"description": "Catégorie introuvable"},
    },
)
def retirerCategorie(categorieId: int):
    service.retirerCategorie(categorieId)
    return Response(status_code=204)