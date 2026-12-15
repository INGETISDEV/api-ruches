from tests.outils import client

ADMIN = {"X-Role": "admin"}


def test_lire_site_existant():
    r = client.get("/sites/SN-CASA")
    assert r.status_code == 200
    assert r.json()["nom"] == "Ziguinchor"


def test_lire_site_introuvable():
    r = client.get("/sites/SN-XXXX")
    assert r.status_code == 404
    assert r.json() == {"erreur": "site_introuvable", "message": "Le site SN-XXXX n'existe pas"}


def test_supprimer_site_introuvable():
    r = client.delete("/sites/SN-XXXX", headers=ADMIN)
    assert r.status_code == 404
    assert r.json()["erreur"] == "site_introuvable"


def test_supprimer_site_existant():
    r = client.delete("/sites/SN-KOLD", headers=ADMIN)
    assert r.status_code == 204
    assert client.get("/sites/SN-KOLD").json()["erreur"] == "site_introuvable"


def test_supprimer_site_sans_role_admin():
    r = client.delete("/sites/SN-KOLD")
    assert r.status_code == 403
