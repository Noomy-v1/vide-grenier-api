from typing import Optional

from fastapi import APIRouter, Response
from fastapi.responses import JSONResponse
from fastapi import Request
from fastapi.exceptions import RequestValidationError
from fastapi.routing import APIRoute

from app.AccèsAuxDonnées.DonnéesMémoire.quartiers import quartiers
from app.Interface.DTO.Quartiers.QuartiersRéponse import QuartierReponse
from app.Interface.DTO.Quartiers.QuartiersCréation import QuartierCréation
from app.Interface.DTO.Quartiers.QuartiersModification import QuartierModification

class Route400(APIRoute):
    def get_route_handler(self):
        handler_original = super().get_route_handler()

        async def handler_avec_400(request: Request):
            try:
                return await handler_original(request)
            except RequestValidationError:
                return JSONResponse(
                    status_code=400,
                    content={"code": "REQUETE_INVALIDE", "message": "Requête invalide"},
                )

        return handler_avec_400
    
routeur = APIRouter(prefix="/quartiers", tags=["Quartiers"], route_class=Route400)

@routeur.get("", response_model=list[QuartierReponse])
def consulter_quartiers(recherche: Optional[str] = None, arrondissement: Optional[str] = None):
    resultat = quartiers
    if recherche:
        resultat = [q for q in resultat if recherche.lower() in q["nom"].lower() or recherche.lower() in q["arrondissement"].lower()]
    if arrondissement:
        resultat = [q for q in resultat if q["arrondissement"].lower() == arrondissement.lower()]
    return resultat

@routeur.post("", status_code=201, response_model=QuartierReponse)
def creer_quartier(données: QuartierCréation):
    if any(q["nom"].lower() == données.nom.lower() for q in quartiers):
        return JSONResponse(
            status_code=409,
            content={"code": "QUARTIER_EXISTANT", "message": "Quartier déjà existant"},
        )
    nouvel_id = max((q["id"] for q in quartiers), default=2000) + 1
    nouveau = {"id": nouvel_id, "nom":données.nom, "arrondissement":données.arrondissement}
    quartiers.append(nouveau)
    return nouveau

@routeur.get("/{quartierId}", response_model=QuartierReponse)
def consulter_quartier(quartierId: int):
    quartier = next((q for q in quartiers if q["id"] == quartierId), None)
    if quartier is None:
        return JSONResponse(
            status_code=404,
            content={"code": "QUARTIER_INTROUVABLE", "message": "Quartier introuvable"},
        )
    return quartier

@routeur.patch("/{quartierId}", response_model=QuartierReponse)
def modifier_quartier(quartierId: int, données: QuartierModification):
    quartier = next((q for q in quartiers if q["id"] == quartierId), None)
    if quartier is None:
        return JSONResponse(
            status_code=404,
            content={"code": "QUARTIER_INTROUVABLE", "message": "Quartier introuvable"},
        )
    if ("nom" in données.model_fields_set and not données.nom) or ("arrondissement" in données.model_fields_set and not données.arrondissement):
        return JSONResponse(
        status_code=400,
        content={"code": "REQUETE_INVALIDE", "message": "Le nom ou l'arrondissement ne peut pas être vide ou nul"},
        )
    if données.nom is not None and any(q["nom"].lower() == données.nom.lower() and q["id"] != quartierId for q in quartiers):
        return JSONResponse(
            status_code=409,
            content={"code": "QUARTIER_EXISTANT", "message": "Quartier déjà existant"},
        )
    if données.nom is not None:
        quartier["nom"] = données.nom
    if données.arrondissement is not None:
        quartier["arrondissement"] = données.arrondissement
    return quartier

@routeur.delete("/{quartierId}", status_code=204)
def supprimer_quartier(quartierId: int):
    quartier = next((q for q in quartiers if q["id"] == quartierId), None)
    if quartier is None:
        return JSONResponse(
            status_code=404,
            content={"code": "QUARTIER_INTROUVABLE", "message": "Quartier introuvable"}
        )
    quartiers.remove(quartier)
    return Response(status_code=204)

