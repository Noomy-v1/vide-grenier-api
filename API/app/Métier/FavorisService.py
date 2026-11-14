from datetime import datetime, timezone

from app.AccèsAuxDonnées.DonnéesMémoire.favoris import favoris, articles_connus
from app.Métier.Exceptions.ExceptionsMétier import ConflitException, RessourceIntrouvableException


def consulter_favoris():
    return favoris


def ajouter_favori(article_id: int, notification_baisse_prix: bool):
    article = next((a for a in articles_connus if a["id"] == article_id), None)
    if article is None:
        raise RessourceIntrouvableException("Article introuvable", code="ARTICLE_INTROUVABLE")

    if any(f["article"]["id"] == article_id for f in favoris):
        raise ConflitException("Article déjà dans les favoris", code="FAVORI_EXISTANT")

    nouveau = {
        "id": max((f["id"] for f in favoris), default=6000) + 1,
        "article": article,
        "notificationBaissePrix": notification_baisse_prix,
        "dateAjout": datetime.now(timezone.utc).isoformat(),
    }
    favoris.append(nouveau)
    return nouveau


def modifier_favori(favori_id: int, notification_baisse_prix: bool):
    favori = _trouver_favori(favori_id)
    favori["notificationBaissePrix"] = notification_baisse_prix
    return favori


def supprimer_favori(favori_id: int):
    favori = _trouver_favori(favori_id)
    favoris.remove(favori)


def _trouver_favori(favori_id: int):
    favori = next((f for f in favoris if f["id"] == favori_id), None)
    if favori is None:
        raise RessourceIntrouvableException("Favori introuvable", code="FAVORI_INTROUVABLE")
    return favori