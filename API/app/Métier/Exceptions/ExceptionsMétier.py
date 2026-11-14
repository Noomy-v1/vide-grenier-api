"""Exceptions de la couche Métier.

Ces exceptions ne connaissent ni HTTP ni SQL : elles portent seulement un code
fonctionnel et un message. Ce sont les gestionnaires globaux de la couche
Interface (app/Interface/gestionnaires_erreurs.py) qui les convertissent en
codes HTTP (400, 403, 404, 409) et en corps {code, message}.
"""


class ErreurMétierException(Exception):
    """Classe de base de toutes les erreurs métier."""

    code_par_défaut = "ERREUR_METIER"
    message_par_défaut = "Une erreur métier est survenue."

    def __init__(self, message: str | None = None, code: str | None = None):
        self.code = code or self.code_par_défaut
        self.message = message or self.message_par_défaut
        super().__init__(self.message)


class DonnéeInvalideException(ErreurMétierException):
    """La donnée est incohérente ou ne respecte pas une règle (→ 400)."""

    code_par_défaut = "DONNEES_INVALIDES"
    message_par_défaut = "Les données fournies sont invalides."


class AccèsInterditException(ErreurMétierException):
    """L'utilisateur n'a pas le droit d'effectuer l'opération (→ 403)."""

    code_par_défaut = "ACCES_INTERDIT"
    message_par_défaut = "Accès interdit."


class RessourceIntrouvableException(ErreurMétierException):
    """La ressource demandée n'existe pas (→ 404)."""

    code_par_défaut = "RESSOURCE_INTROUVABLE"
    message_par_défaut = "Ressource introuvable."


class ConflitException(ErreurMétierException):
    """L'opération entre en conflit avec l'état actuel (→ 409)."""

    code_par_défaut = "CONFLIT"
    message_par_défaut = "Conflit avec l'état actuel de la ressource."
