from fastapi import APIRouter

from app.Interface.DTO.Favoris.FavorisCréation import FavoriCréation
from app.Interface.DTO.Favoris.FavorisModification import FavoriModification
from app.Interface.DTO.Favoris.FavorisRéponse import FavoriRéponse
from app.Métier import FavorisService

routeur = APIRouter(prefix="/favoris", tags=["Favoris"])


@routeur.get("", response_model=list[FavoriRéponse])
def consulter_favoris():
    return FavorisService.consulter_favoris()


@routeur.post("", status_code=201, response_model=FavoriRéponse)
def ajouter_favori(données: FavoriCréation):
    return FavorisService.ajouter_favori(données.articleId, données.notificationBaissePrix)


@routeur.patch("/{favori_id}", response_model=FavoriRéponse)
def modifier_favori(favori_id: int, données: FavoriModification):
    return FavorisService.modifier_favori(favori_id, données.notificationBaissePrix)


@routeur.delete("/{favori_id}", status_code=204)
def supprimer_favori(favori_id: int):
    FavorisService.supprimer_favori(favori_id)