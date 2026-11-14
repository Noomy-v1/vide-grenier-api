-- Base SÉPARÉE pour les tests automatisés : on ne vide jamais les vraies
-- données. Le service `tests` du docker-compose.yml s'y connecte via .env.test.

CREATE DATABASE IF NOT EXISTS vide_grenier_test;

-- L'utilisateur applicatif (créé par MARIADB_USER) n'a des droits que sur la
-- base réelle : sans cette ligne, les tests échouent avec « Access denied ».
-- (Si vous changez MARIADB_USER dans .env, changez-le ici aussi.)
GRANT ALL PRIVILEGES ON vide_grenier_test.* TO 'vide_grenier'@'%';
FLUSH PRIVILEGES;

USE vide_grenier_test;

SOURCE /docker-entrypoint-initdb.d/vide_grenier.ldd;
SOURCE /docker-entrypoint-initdb.d/vide_grenier.lmd;
