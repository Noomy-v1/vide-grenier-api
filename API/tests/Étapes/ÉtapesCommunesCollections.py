from pytest_bdd import then, parsers


@then(parsers.parse("le code de retour est {code:d}"))
def verifierCodeRetour(réponse, code):
    assert réponse.status_code == code


@then(parsers.parse("le message d'erreur indique \"{message}\""))
def verifierMessageErreur(réponse, message):
    données = réponse.json()
    assert message in données.get("detail", "").lower()
