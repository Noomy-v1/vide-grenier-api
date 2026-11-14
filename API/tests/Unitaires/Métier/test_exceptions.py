"""Tests unitaires de la couche Métier : les exceptions ne connaissent pas HTTP."""

import pytest

from app.Métier.Exceptions.ExceptionsMétier import (
    AccèsInterditException,
    ConflitException,
    DonnéeInvalideException,
    ErreurMétierException,
    RessourceIntrouvableException,
)


@pytest.mark.parametrize(
    "classe, code",
    [
        (DonnéeInvalideException, "DONNEES_INVALIDES"),
        (AccèsInterditException, "ACCES_INTERDIT"),
        (RessourceIntrouvableException, "RESSOURCE_INTROUVABLE"),
        (ConflitException, "CONFLIT"),
    ],
)
def test_code_et_message_par_défaut(classe, code):
    erreur = classe()
    assert erreur.code == code
    assert erreur.message
    assert isinstance(erreur, ErreurMétierException)


def test_code_et_message_personnalisés():
    erreur = RessourceIntrouvableException("Article introuvable.", code="ARTICLE_INTROUVABLE")
    assert erreur.code == "ARTICLE_INTROUVABLE"
    assert erreur.message == "Article introuvable."
    assert str(erreur) == "Article introuvable."


def test_la_couche_métier_ne_connaît_pas_http():
    erreur = ConflitException()
    assert not hasattr(erreur, "status_code")
    assert not hasattr(erreur, "statut")
