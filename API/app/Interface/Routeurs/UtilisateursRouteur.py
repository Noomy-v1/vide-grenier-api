from typing import Literal, Optional

from fastapi import APIRouter, Response
from fastapi.responses import JSONResponse

from app.AccèsAuxDonnées.DonnéesMémoire.utilisateurs import utilisateurs
from app.Interface.DTO.Utilisateurs.UtilisateursCréation import UtilisateurCréation
from app.Interface.DTO.Utilisateurs.UtilisateursModification import UtilisateurModification
from app.Interface.DTO.Utilisateurs.UtilisateursRemplacement import UtilisateurRemplacement
from app.Interface.DTO.Utilisateurs.UtilisateursRéponse import UtilisateurRéponse

routeur = APIRouter(prefix="/utilisateurs", tags=["Utilisateurs"])


def erreur(statut: int, code: str, message: str) -> JSONResponse:
    return JSONResponse(status_code=statut, content={"code": code, "message": message})


def trouver(utilisateur_id: int) -> Optional[dict]:
    return next((u for u in utilisateurs if u["id"] == utilisateur_id), None)


def courriel_pris(courriel: str, sauf_id: Optional[int] = None) -> bool:
    """Vrai si un AUTRE utilisateur (différent de sauf_id) a déjà ce courriel."""
    return any(
        u["courriel"].lower() == courriel.lower() and u["id"] != sauf_id
        for u in utilisateurs
    )


@routeur.get("", response_model=list[UtilisateurRéponse])
def consulter_utilisateurs(
    quartierId: Optional[int] = None,
    role: Optional[Literal["membre", "moderateur"]] = None,
    recherche: Optional[str] = None,
):
    résultat = list(utilisateurs)
    if quartierId is not None:
        résultat = [u for u in résultat if u["quartierId"] == quartierId]
    if role is not None:
        résultat = [u for u in résultat if u["role"] == role]
    if recherche:
        texte = recherche.lower()
        résultat = [
            u for u in résultat
            if texte in u["prenom"].lower() or texte in u["nom"].lower()
        ]
    return résultat


@routeur.get("/{utilisateur_id}", response_model=UtilisateurRéponse)
def consulter_utilisateur(utilisateur_id: int):
    utilisateur = trouver(utilisateur_id)
    if utilisateur is None:
        return erreur(404, "UTILISATEUR_INTROUVABLE", "Utilisateur introuvable")
    return utilisateur


@routeur.post("", status_code=201, response_model=UtilisateurRéponse)
def créer_utilisateur(données: UtilisateurCréation):
    if courriel_pris(données.courriel):
        return erreur(409, "COURRIEL_EXISTANT", "Ce courriel est déjà utilisé")

    nouveau = {
        "id": max((u["id"] for u in utilisateurs), default=1000) + 1,
        "prenom": données.prenom,
        "nom": données.nom,
        "courriel": données.courriel,
        "role": "membre",
        "telephone": données.telephone,
        "adresse": données.adresse,
        "bio": données.bio,
        "photo": données.photo,
        "quartierId": données.quartierId,
        "soldePortefeuille": 0.0,
    }
    utilisateurs.append(nouveau)
    return nouveau


@routeur.delete("/{utilisateur_id}", status_code=204)
def retirer_utilisateur(utilisateur_id: int):
    utilisateur = trouver(utilisateur_id)
    if utilisateur is None:
        return erreur(404, "UTILISATEUR_INTROUVABLE", "Utilisateur introuvable")
    utilisateurs.remove(utilisateur)
    return Response(status_code=204)


@routeur.put("/{utilisateur_id}", response_model=UtilisateurRéponse)
def remplacer_utilisateur(
    utilisateur_id: int, données: UtilisateurRemplacement, response: Response
):
    if données.id is not None and données.id != utilisateur_id:
        return erreur(400, "IDENTIFIANT_INCOHERENT", "L'identifiant du corps diffère de celui du chemin")
    if courriel_pris(données.courriel, sauf_id=utilisateur_id):
        return erreur(409, "COURRIEL_EXISTANT", "Ce courriel est déjà utilisé")

    existant = trouver(utilisateur_id)
    remplaçant = {
        "id": utilisateur_id,
        "prenom": données.prenom,
        "nom": données.nom,
        "courriel": données.courriel,
        # Le rôle et le solde ne se remplacent pas ici : on les conserve (ou valeurs par défaut).
        "role": existant["role"] if existant else "membre",
        "telephone": données.telephone,
        "adresse": données.adresse,
        "bio": données.bio,
        "photo": données.photo,
        "quartierId": données.quartierId,
        "soldePortefeuille": existant["soldePortefeuille"] if existant else 0.0,
    }

    if existant is None:
        utilisateurs.append(remplaçant)
        response.status_code = 201
    else:
        utilisateurs[utilisateurs.index(existant)] = remplaçant  # en place, sans réassigner la liste
        response.status_code = 200
    return remplaçant


@routeur.patch("/{utilisateur_id}", response_model=UtilisateurRéponse)
def modifier_utilisateur(utilisateur_id: int, données: UtilisateurModification):
    utilisateur = trouver(utilisateur_id)
    if utilisateur is None:
        return erreur(404, "UTILISATEUR_INTROUVABLE", "Utilisateur introuvable")

    changements = données.model_dump(exclude_none=True)
    if "courriel" in changements and courriel_pris(changements["courriel"], sauf_id=utilisateur_id):
        return erreur(409, "COURRIEL_EXISTANT", "Ce courriel est déjà utilisé")

    utilisateur.update(changements)
    return utilisateur
