"""Gestionnaires globaux d'erreurs : seul endroit où les erreurs deviennent du HTTP.

Toutes les réponses d'erreur ont le même corps : {"code": ..., "message": ...}
(schéma « Erreur » de openapi.yml). Une donnée invalide donne 400 (et non 422).
"""

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as ErreurHTTPStarlette

from app.Métier.Exceptions.ExceptionsMétier import (
    AccèsInterditException,
    ConflitException,
    DonnéeInvalideException,
    ErreurMétierException,
    RessourceIntrouvableException,
)

# Correspondance exception métier → code HTTP (les plus spécifiques d'abord).
STATUTS_HTTP: list[tuple[type[ErreurMétierException], int]] = [
    (DonnéeInvalideException, 400),
    (AccèsInterditException, 403),
    (RessourceIntrouvableException, 404),
    (ConflitException, 409),
]

CODES_PAR_STATUT = {
    400: "REQUETE_INVALIDE",
    401: "NON_AUTHENTIFIE",
    403: "ACCES_INTERDIT",
    404: "RESSOURCE_INTROUVABLE",
    405: "METHODE_NON_AUTORISEE",
    409: "CONFLIT",
}


def réponse_erreur(statut: int, code: str, message: str) -> JSONResponse:
    return JSONResponse(status_code=statut, content={"code": code, "message": message})


def statut_http(erreur: ErreurMétierException) -> int:
    for type_erreur, statut in STATUTS_HTTP:
        if isinstance(erreur, type_erreur):
            return statut
    return 400


async def gérer_erreur_métier(requête: Request, erreur: ErreurMétierException) -> JSONResponse:
    return réponse_erreur(statut_http(erreur), erreur.code, erreur.message)


async def gérer_validation(requête: Request, erreur: RequestValidationError) -> JSONResponse:
    return réponse_erreur(400, "REQUETE_INVALIDE", "Requête invalide.")


async def gérer_erreur_http(requête: Request, erreur: ErreurHTTPStarlette) -> JSONResponse:
    code = CODES_PAR_STATUT.get(erreur.status_code, "ERREUR_HTTP")
    message = erreur.detail if isinstance(erreur.detail, str) else "Erreur."
    return réponse_erreur(erreur.status_code, code, message)


async def gérer_erreur_imprévue(requête: Request, erreur: Exception) -> JSONResponse:
    """Filet de sécurité : même une erreur imprévue garde le format {code, message}."""
    return réponse_erreur(500, "ERREUR_INTERNE", "Erreur interne du serveur.")


def enregistrer_gestionnaires(app: FastAPI) -> None:
    app.add_exception_handler(ErreurMétierException, gérer_erreur_métier)
    app.add_exception_handler(RequestValidationError, gérer_validation)
    app.add_exception_handler(ErreurHTTPStarlette, gérer_erreur_http)
    app.add_exception_handler(Exception, gérer_erreur_imprévue)
