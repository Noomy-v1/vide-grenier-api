from datetime import datetime, timezone
from typing import Optional

from fastapi import APIRouter
from fastapi.responses import JSONResponse

from app.AccèsAuxDonnées.DonnéesMémoire.portefeuilles import portefeuilles
from app.Interface.DTO.Portefeuilles.PortefeuillesRéponse import MouvementRéponse, PortefeuilleRéponse

TYPES_DE_MOUVEMENT = ["vente_creditee", "depot", "retrait", "achat_debite", "correction_moderateur"]

routeur = APIRouter(prefix="/utilisateurs/{utilisateur_id}/portefeuille", tags=["Portefeuilles"])


@routeur.get("", response_model=PortefeuilleRéponse)
def consulter_portefeuille(utilisateur_id: int):
    portefeuille = next((p for p in portefeuilles if p["utilisateurId"] == utilisateur_id), None)
    if portefeuille is None:
        return JSONResponse(
            status_code=404,
            content={"code": "PORTEFEUILLE_INTROUVABLE", "message": "Portefeuille introuvable"},
        )

    return portefeuille



@routeur.get("/mouvements", response_model=list[MouvementRéponse])
def consulter_mouvements(utilisateur_id: int, type: Optional[str] = None):
    portefeuille = next((p for p in portefeuilles if p["utilisateurId"] == utilisateur_id), None)
    if portefeuille is None:
        return JSONResponse(
            status_code=404,
            content={"code": "PORTEFEUILLE_INTROUVABLE", "message": "Portefeuille introuvable"},
        )

    if type is not None and type not in TYPES_DE_MOUVEMENT:
        return JSONResponse(
            status_code=400,
            content={"code": "TYPE_INVALIDE", "message": "Type de mouvement invalide"},
        )

    mouvements = portefeuille["mouvements"]
    if type is not None:
        mouvements = [m for m in mouvements if m["type"] == type]

    return sorted(mouvements, key=lambda m: m["date"], reverse=True)



@routeur.post("/mouvements", status_code=201, response_model=MouvementRéponse)
def créer_mouvement(utilisateur_id: int, données: dict):
    portefeuille = next((p for p in portefeuilles if p["utilisateurId"] == utilisateur_id), None)
    if portefeuille is None:
        return JSONResponse(
            status_code=404,
            content={"code": "PORTEFEUILLE_INTROUVABLE", "message": "Portefeuille introuvable"},
        )

    type_mouvement = données.get("type")
    montant = données.get("montant")
    montant_valide = isinstance(montant, (int, float)) and not isinstance(montant, bool) and montant > 0
    if type_mouvement != "retrait" or not montant_valide:
        return JSONResponse(
            status_code=400,
            content={"code": "DONNEES_INVALIDES", "message": "Type ou montant invalide"},
        )

    if type_mouvement == "retrait" and montant > portefeuille["solde"]:
        return JSONResponse(
            status_code=409,
            content={"code": "SOLDE_INSUFFISANT", "message": "Solde insuffisant"},
        )

    tous_les_ids = [m["id"] for p in portefeuilles for m in p["mouvements"]]
    nouveau = {
        "id": max(tous_les_ids, default=7000) + 1,
        "utilisateurId": utilisateur_id,
        "commandeId": None,
        "type": type_mouvement,
        "montant": montant,
        "date": datetime.now(timezone.utc).isoformat(),
        "statut": "en_attente" if type_mouvement == "retrait" else "traite",
    }
    portefeuille["mouvements"].append(nouveau)

    portefeuille["solde"] = round(portefeuille["solde"] - montant, 2)

    return nouveau



@routeur.patch("/mouvements/{mouvement_id}", response_model=MouvementRéponse)
def corriger_mouvement(utilisateur_id: int, mouvement_id: int, données: dict):
    portefeuille = next((p for p in portefeuilles if p["utilisateurId"] == utilisateur_id), None)
    mouvement = None
    if portefeuille is not None:
        mouvement = next((m for m in portefeuille["mouvements"] if m["id"] == mouvement_id), None)
    if mouvement is None:
        return JSONResponse(
            status_code=404,
            content={"code": "MOUVEMENT_INTROUVABLE", "message": "Mouvement introuvable"},
        )

    montant = données.get("montant")
    montant_valide = isinstance(montant, (int, float)) and not isinstance(montant, bool) and montant > 0
    if not montant_valide:
        return JSONResponse(
            status_code=400,
            content={"code": "DONNEES_INVALIDES", "message": "Montant invalide"},
        )

    différence = montant - mouvement["montant"]
    if mouvement["type"] in ("achat_debite", "retrait"):
        différence = -différence

    nouveau_solde = round(portefeuille["solde"] + différence, 2)
    if nouveau_solde < 0:
        return JSONResponse(
            status_code=400,
            content={"code": "SOLDE_NEGATIF", "message": "La correction rendrait le solde négatif"},
        )

    mouvement["montant"] = montant
    portefeuille["solde"] = nouveau_solde

    return mouvement

@routeur.delete("/mouvements/{mouvement_id}", status_code=204)
def annuler_retrait(utilisateur_id: int, mouvement_id: int):
    portefeuille = next((p for p in portefeuilles if p["utilisateurId"] == utilisateur_id), None)
    mouvement = None
    if portefeuille is not None:
        mouvement = next((m for m in portefeuille["mouvements"] if m["id"] == mouvement_id), None)
    if mouvement is None:
        return JSONResponse(
            status_code=404,
            content={"code": "MOUVEMENT_INTROUVABLE", "message": "Mouvement introuvable"},
        )

    if mouvement["type"] != "retrait" or mouvement.get("statut") != "en_attente":
        return JSONResponse(
            status_code=409,
            content={"code": "MOUVEMENT_NON_ANNULABLE", "message": "Seul un retrait en attente peut être annulé"},
        )

    portefeuille["mouvements"].remove(mouvement)
    portefeuille["solde"] = round(portefeuille["solde"] + mouvement["montant"], 2)