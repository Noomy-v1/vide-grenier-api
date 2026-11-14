FROM python:3.13-slim

WORKDIR /code

# Les dépendances d'abord : cette couche est réutilisée tant que dependances.txt ne change pas
COPY ./dependances.txt /code/dependances.txt
RUN pip install --no-cache-dir --upgrade -r /code/dependances.txt

COPY app /code/app

# Pas de CMD : chaque service du docker-compose définit sa propre commande
