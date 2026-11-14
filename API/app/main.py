import importlib
import pkgutil

from fastapi import FastAPI

from app.Interface import Routeurs
from app.Interface.gestionnaires_erreurs import enregistrer_gestionnaires

app = FastAPI(title="API Vide-grenier")

# Format d'erreur uniforme {code, message} pour toute l'API.
enregistrer_gestionnaires(app)


# Branche automatiquement tout routeur défini dans app/Interface/Routeurs/.
# Un fichier <Collection>Routeur.py est pris en compte s'il contient une variable `routeur`.
# Personne n'a donc à modifier main.py pour ajouter sa collection.
for module_info in pkgutil.iter_modules(Routeurs.__path__):
    module = importlib.import_module(f"{Routeurs.__name__}.{module_info.name}")
    if hasattr(module, "routeur"):
        app.include_router(module.routeur)


@app.get("/")
def envoyer_salutations():
    return {"message": "Bonjour, API Vide-grenier!"}
