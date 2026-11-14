from app.AccèsAuxDonnées.DonnéesMémoire.categories import categories
from app.Métier.Exceptions.ExceptionsMétier import (
    ConflitException,
    RessourceIntrouvableException,
)


class CatégoriesService:
    def consulterCategories(self):
        return categories

    def consulterCategorie(self, categorieId: int):
        categorie = next(
            (c for c in categories if c["id"] == categorieId),
            None,
        )

        if categorie is None:
            raise RessourceIntrouvableException(
                code="CATEGORIE_INTROUVABLE",
                message="Catégorie introuvable.",
            )

        return categorie

    def _verifierNomDisponible(
        self,
        nom: str,
        categorieId: int | None = None,
    ):
        nom_deja_utilise = any(
            c["nom"] == nom and c["id"] != categorieId
            for c in categories
        )

        if nom_deja_utilise:
            raise ConflitException(
                code="CATEGORIE_EXISTANTE",
                message="Une catégorie portant ce nom existe déjà.",
            )

    def creerCategorie(
        self,
        nom: str,
        description: str | None = None,
    ):
        self._verifierNomDisponible(nom)

        nouvel_id = max(
            (c["id"] for c in categories),
            default=3000,
        ) + 1

        categorie = {
            "id": nouvel_id,
            "nom": nom,
            "description": description,
        }

        categories.append(categorie)
        return categorie

    def modifierCategorie(
        self,
        categorieId: int,
        changements: dict,
    ):
        categorie = self.consulterCategorie(categorieId)

        if "nom" in changements:
            self._verifierNomDisponible(
                changements["nom"],
                categorieId,
            )

        categorie.update(changements)
        return categorie

    def retirerCategorie(self, categorieId: int):
        categorie = self.consulterCategorie(categorieId)
        categories.remove(categorie)