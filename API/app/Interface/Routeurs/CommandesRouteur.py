from datetime import datetime, timezone
from fastapi import APIRouter
from fastapi.responses import JSONResponse
from app.AccèsAuxDonnées.DonnéesMémoire.commandes import commandes, articles_connus
from app.Interface.DTO.Commandes.CommandesModification import CommandeModification
from app.Interface.DTO.Commandes.CommandesReponse import CommandeReponse
from app.Interface.DTO.Commandes.CommandesCréation import CommandeCréation

routeur = APIRouter(prefix="/commandes", tags=["Commandes"])

STATUTS_COMMANDE = ["en_attente", "payee", "annulee"]

STATUTS_MODIFIABLES = ["payee", "annulee"]

MODES_LIVRAISON = ["ramassage", "livraison"]

FRAIS_LIVRAISON = 7.0

ACHETEUR_PROVISOIRE = 1001

STATUTS_ACTIFS = ["en_attente", "payee"]

TRANSITIONS_PERMISES = {
    "en_attente": ["payee", "annulee"],
    "payee": [],
    "annulee": [],
}


@routeur.get("", response_model=list[CommandeReponse])
def consulter_commandes(statut: str | None = None):
    if statut is not None and statut not in STATUTS_COMMANDE:
        return JSONResponse(
            status_code=400,
            content={
                "code": "STATUT_INVALIDE",
                "message": "Statut invalide : le statut doit être en_attente, payee ou annulee",
            },
        )

    if statut is None:
        return commandes
    return [c for c in commandes if c["statut"] == statut]


@routeur.patch("/{commande_id}", response_model=CommandeReponse)
def modifier_commande(commande_id: int, données: CommandeModification):
    if données.statut is None:
        return JSONResponse(
            status_code=400,
            content={
                "code": "STATUT_MANQUANT",
                "message": "Statut manquant : le statut est obligatoire",
            },
        )

    if données.statut not in STATUTS_MODIFIABLES:
        return JSONResponse(
            status_code=400,
            content={
                "code": "STATUT_INVALIDE",
                "message": "Statut invalide : le statut doit être payee ou annulee",
            },
        )

    commande = next((c for c in commandes if c["id"] == commande_id), None)
    if commande is None:
        return JSONResponse(
            status_code=404,
            content={
                "code": "COMMANDE_INTROUVABLE",
                "message": "Commande introuvable : aucune commande ne correspond à cet identifiant",
            },
        )

    if données.statut not in TRANSITIONS_PERMISES[commande["statut"]]:
        return JSONResponse(
            status_code=409,
            content={
                "code": "CHANGEMENT_STATUT_IMPOSSIBLE",
                "message": "Changement de statut impossible : seule une commande en_attente peut être payée ou annulée",
            },
        )

    commande["statut"] = données.statut
    return commande


@routeur.post("", status_code=201, response_model=CommandeReponse)
def creer_commande(données: CommandeCréation):
    if données.articleId is None:
        return JSONResponse(
            status_code=400,
            content={
                "code": "ARTICLE_ID_MANQUANT",
                "message": "Identifiant d'article manquant : l'identifiant de l'article est obligatoire",
            },
        )

    try:
        article_id = int(données.articleId)
    except ValueError:
        return JSONResponse(
            status_code=400,
            content={
                "code": "ARTICLE_ID_INVALIDE",
                "message": "Identifiant d'article invalide : l'identifiant doit être un nombre entier",
            },
        )

    if données.modeLivraison not in MODES_LIVRAISON:
        return JSONResponse(
            status_code=400,
            content={
                "code": "MODE_LIVRAISON_INVALIDE",
                "message": "Mode de livraison invalide : le mode doit être ramassage ou livraison",
            },
        )

    article = next((a for a in articles_connus if a["id"] == article_id), None)
    if article is None:
        return JSONResponse(
            status_code=404,
            content={
                "code": "ARTICLE_INTROUVABLE",
                "message": "Article introuvable : aucun article ne correspond à cet identifiant",
            },
        )

    if données.modeLivraison not in article["modesLivraisonOfferts"]:
        return JSONResponse(
            status_code=400,
            content={
                "code": "MODE_LIVRAISON_NON_OFFERT",
                "message": "Mode de livraison non offert : cet article n'offre pas ce mode de livraison",
            },
        )

    if article["statut"] != "disponible":
        return JSONResponse(
            status_code=409,
            content={
                "code": "ARTICLE_INDISPONIBLE",
                "message": "Article indisponible : l'article n'est plus disponible",
            },
        )

    if any(c["article"]["id"] == article["id"] and c["statut"] in STATUTS_ACTIFS for c in commandes):
        return JSONResponse(
            status_code=409,
            content={
                "code": "ARTICLE_INDISPONIBLE",
                "message": "Article indisponible : l'article fait déjà l'objet d'une commande",
            },
        )

    frais = FRAIS_LIVRAISON if données.modeLivraison == "livraison" else 0.0
    nouvelle = {
        "id": max((c["id"] for c in commandes), default=5000) + 1,
        "article": article,
        "acheteurId": ACHETEUR_PROVISOIRE,
        "vendeurId": article["vendeurId"],
        "dateCreation": datetime.now(timezone.utc).isoformat(),
        "statut": "en_attente",
        "modeLivraison": données.modeLivraison,
        "prixArticle": article["prix"],
        "fraisLivraison": frais,
        "total": article["prix"] + frais,
    }
    commandes.append(nouvelle)
    return nouvelle


@routeur.get("/{commande_id}", response_model=CommandeReponse)
def consulter_commande(commande_id: int):
    commande = None
    for c in commandes:
        if c["id"] == commande_id:
            commande = c
            break

    if commande is None:
        return JSONResponse(
            status_code=404,
            content={
                "code": "COMMANDE_INTROUVABLE",
                "message": "Commande introuvable : aucune commande ne correspond à cet identifiant",
            },
        )
    return commande
