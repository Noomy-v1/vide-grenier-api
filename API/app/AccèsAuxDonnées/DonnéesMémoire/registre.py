"""Registre des collections gardées en mémoire.

Chaque collection enregistre sa liste ici. La fixture de réinitialisation de
tests/conftest.py restaure toutes les listes enregistrées après chaque test,
sans que personne n'ait à modifier conftest.py.
"""

collections_en_mémoire: dict[str, list] = {}


def enregistrer(nom: str, liste: list) -> list:
    """Enregistre une liste en mémoire sous le nom de sa collection et la retourne."""
    collections_en_mémoire[nom] = liste
    return liste
