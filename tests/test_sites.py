from tests.outils import client

ADMIN = {"X-Role": "admin"}
APICULTEUR = {"X-Role": "apiculteur"}

NOUVEAU_SITE = {"id": "SN-TAMB", "nom": "Tambacounda", "pays": "Sénégal", "climat": "sahélien"}

def test_creer_site_admin():
    reponse = client.post("/sites", json=NOUVEAU_SITE, headers=ADMIN)
    assert reponse.status_code == 201

def test_creer_site_apiculteur_refuse():
    reponse = client.post("/sites", json=NOUVEAU_SITE, headers=APICULTEUR)
    assert reponse.status_code == 403

def test_supprimer_site_sans_role_refuse():
    reponse = client.delete("/sites/SN-CASA")
    assert reponse.status_code == 403

def test_supprimer_site_admin():
    reponse = client.delete("/sites/SN-CASA", headers=ADMIN)
    assert reponse.status_code == 204

def test_supprimer_site_introuvable():
    reponse = client.delete("/sites/SN-XXXX", headers=ADMIN)
    assert reponse.status_code == 404
    assert reponse.json()["erreur"] == "site_introuvable"

def test_creer_ruche_sur_site_introuvable():
    fiche = {"id": "SN-XXXX-001", "id_site": "SN-XXXX", "cooperative": "Coop. Test",
             "latitude_ref": 12.5, "longitude_ref": -16.2, "poids_kg": 30}
    reponse = client.post("/ruches", json=fiche, headers=APICULTEUR)
    assert reponse.status_code == 404
    assert reponse.json()["erreur"] == "site_introuvable"

def test_creer_ruche_admin_refuse():
    fiche = {"id": "SN-CASA-030", "id_site": "SN-CASA", "cooperative": "Coop. Test",
             "latitude_ref": 12.5, "longitude_ref": -16.2, "poids_kg": 30}
    reponse = client.post("/ruches", json=fiche, headers=ADMIN)
    assert reponse.status_code == 403
