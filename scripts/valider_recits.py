#!/usr/bin/env python3
"""Valide les fichiers YAML de récits et scénarios du projet.

Vérifie :
- que chaque fichier .yml/.yaml se parse sans erreur de syntaxe ;
- qu'aucun id de récit n'est utilisé deux fois ;
- qu'aucun id de scénario n'est utilisé deux fois ;
- que chaque scenario_source référencé par un récit existe bien parmi
  les scénarios définis quelque part dans le dépôt.
"""
import sys
import glob
import yaml

erreurs = []

recit_ids = {}          # id -> liste de fichiers où il apparaît
scenario_ids = {}       # id -> liste de fichiers
scenario_sources = []   # (id_recit, scenario_source, fichier)

fichiers = sorted(set(
    glob.glob("**/*.yml", recursive=True) + glob.glob("**/*.yaml", recursive=True)
))

if not fichiers:
    print("Aucun fichier YAML trouvé dans le dépôt.")
    sys.exit(1)

for chemin in fichiers:
    try:
        with open(chemin, encoding="utf-8") as f:
            contenu = yaml.safe_load(f)
    except yaml.YAMLError as e:
        erreurs.append(f"{chemin} : erreur de syntaxe YAML — {e}")
        continue

    if not isinstance(contenu, dict):
        continue

    for recit in contenu.get("recits", []) or []:
        rid = recit.get("id")
        if rid:
            recit_ids.setdefault(rid, []).append(chemin)
        src = recit.get("scenario_source")
        if src:
            scenario_sources.append((rid, src, chemin))

    for scenario in contenu.get("scenarios", []) or []:
        sid = scenario.get("id")
        if sid:
            scenario_ids.setdefault(sid, []).append(chemin)

for rid, fichiers_trouves in recit_ids.items():
    if len(fichiers_trouves) > 1:
        erreurs.append(f"id de récit dupliqué « {rid} » dans : {', '.join(fichiers_trouves)}")

for sid, fichiers_trouves in scenario_ids.items():
    if len(fichiers_trouves) > 1:
        erreurs.append(f"id de scénario dupliqué « {sid} » dans : {', '.join(fichiers_trouves)}")

for rid, src, chemin in scenario_sources:
    if src not in scenario_ids:
        erreurs.append(f"{chemin} : le récit « {rid} » référence scenario_source « {src} », introuvable")

if erreurs:
    print("Problèmes détectés dans les récits/scénarios :\n")
    for e in erreurs:
        print(f"  - {e}")
    sys.exit(1)

print(
    f"OK — {len(fichiers)} fichiers vérifiés, "
    f"{len(recit_ids)} récits, {len(scenario_ids)} scénarios, aucun problème."
)
