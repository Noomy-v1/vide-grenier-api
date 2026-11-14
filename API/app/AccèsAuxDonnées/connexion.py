import os

import pymysql
from pymysql.cursors import DictCursor


def obtenir_connexion():
    return pymysql.connect(
        host=os.getenv("BD_HOTE", "bd"),
        port=int(os.getenv("BD_PORT", "3306")),
        database=os.getenv("BD_NOM"),
        user=os.getenv("BD_UTILISATEUR"),
        password=os.getenv("BD_MOT_DE_PASSE"),
        charset="utf8mb4",
        cursorclass=DictCursor,
    )
