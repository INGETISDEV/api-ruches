from app.donnees import trouver_site
from tests.outils import client


def test_supprimer_site_inconnu():
    reponse = client.delete("/sites/SN-TEST", headers={"X-Role": "admin"})

    assert reponse.status_code == 404
    assert reponse.json()["erreur"] == "site_introuvable"
    assert reponse.json()["message"] == "Le site SN-TEST n'existe pas"


def test_synchroniser_site_inconnu():
    reponse = client.get("/sites/SN-TEST/synchronisation")

    assert reponse.status_code == 404
    assert reponse.json()["erreur"] == "site_introuvable"


def test_supprimer_site_existant():
    reponse = client.delete("/sites/SN-CASA", headers={"X-Role": "admin"})

    assert reponse.status_code == 204
    assert trouver_site("SN-CASA") is None
    assert client.delete("/sites/SN-CASA", headers={"X-Role": "admin"}).status_code == 404


def test_synchroniser_site_existant():
    reponse = client.get("/sites/SN-CASA/synchronisation")

    assert reponse.status_code == 200
    assert reponse.json()["id_site"] == "SN-CASA"
    assert reponse.json()["etat"] == "en ligne"
