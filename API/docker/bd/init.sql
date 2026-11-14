-- Exécuté automatiquement à la PREMIÈRE création du volume de la BD
-- (docker-entrypoint-initdb.d). Crée la base réelle et y charge le schéma
-- et les données de départ.

CREATE DATABASE IF NOT EXISTS vide_grenier;
USE vide_grenier;

SOURCE /docker-entrypoint-initdb.d/vide_grenier.ldd;
SOURCE /docker-entrypoint-initdb.d/vide_grenier.lmd;
