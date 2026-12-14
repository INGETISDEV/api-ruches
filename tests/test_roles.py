from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

RUCHE = {"id": "SN-CASA-099", "id_site": "SN-CASA", "cooperative": "Coop. Test",
         "latitude_ref": 12.5, "longitude_ref": -16.2, "poids_kg": 30}
SITE = {"id": "SN-TEST", "nom": "Test", "pays": "Sénégal", "climat": "tropical"}


def test_creer_ruche_apiculteur_ok():
    r = client.post("/ruches", json=RUCHE, headers={"x-role": "apiculteur"})
    assert r.status_code == 201


def test_creer_ruche_refuse_sans_role_ou_admin():
    assert client.post("/ruches", json=RUCHE).status_code == 403
    assert client.post("/ruches", json=RUCHE, headers={"x-role": "admin"}).status_code == 403


def test_creer_site_admin_ok_puis_supprimer():
    assert client.post("/sites", json=SITE, headers={"x-role": "admin"}).status_code == 201
    assert client.delete("/sites/SN-TEST", headers={"x-role": "admin"}).status_code == 204


def test_site_refuse_non_admin():
    for h in ({}, {"x-role": "apiculteur"}):
        assert client.post("/sites", json=SITE, headers=h).status_code == 403
        assert client.delete("/sites/SN-CASA", headers=h).status_code == 403
