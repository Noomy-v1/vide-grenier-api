#!/bin/bash
# Génère public/index.html qui liste automatiquement toutes les
# présentations trouvées dans public/presentations/.
set -e

{
  echo "<!DOCTYPE html><html lang=\"fr\"><head><meta charset=\"utf-8\">"
  echo "<title>Présentations — API Vide Grenier</title></head><body>"
  echo "<h1>Présentations — API Vide Grenier</h1><ul>"
  for f in public/presentations/*.html; do
    name=$(basename "$f" .html)
    titre=$(echo "$name" | sed 's/-/ /g')
    echo "<li><a href=\"presentations/$(basename "$f")\">$titre</a></li>"
  done
  echo "</ul></body></html>"
} > public/index.html