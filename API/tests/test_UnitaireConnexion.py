from app.AccèsAuxDonnées import connexion


def simuler_connect(monkeypatch):
    paramètres = {}

    def connect(**reçus):
        paramètres.update(reçus)
        return "connexion"

    monkeypatch.setattr(connexion.pymysql, "connect", connect)
    return paramètres


def test_connexion_avec_les_variables_d_environnement(monkeypatch):
    monkeypatch.setenv("BD_HOTE", "serveur")
    monkeypatch.setenv("BD_PORT", "3307")
    monkeypatch.setenv("BD_NOM", "vide_grenier_test")
    monkeypatch.setenv("BD_UTILISATEUR", "vide_grenier")
    monkeypatch.setenv("BD_MOT_DE_PASSE", "secret")
    paramètres = simuler_connect(monkeypatch)

    assert connexion.obtenir_connexion() == "connexion"
    assert paramètres["host"] == "serveur"
    assert paramètres["port"] == 3307
    assert paramètres["database"] == "vide_grenier_test"
    assert paramètres["user"] == "vide_grenier"
    assert paramètres["password"] == "secret"


def test_hôte_et_port_par_défaut(monkeypatch):
    monkeypatch.delenv("BD_HOTE", raising=False)
    monkeypatch.delenv("BD_PORT", raising=False)
    paramètres = simuler_connect(monkeypatch)

    connexion.obtenir_connexion()
    assert paramètres["host"] == "bd"
    assert paramètres["port"] == 3306
