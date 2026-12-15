from tests.outils import client


def test_suppression_site_inexistant():
    reponse = client.delete("/sites/SN-XXXX")

    assert reponse.status_code == 404
    assert reponse.json()["erreur"] == "site_introuvable"
