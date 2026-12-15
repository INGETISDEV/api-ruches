from tests.outils import HEADERS_ADMIN, HEADERS_APICULTEUR, client


def test_lister_sites():
    reponse = client.get("/sites")
    assert reponse.status_code == 200
    assert len(reponse.json()) == 4


def test_lire_site_existant():
    reponse = client.get("/sites/SN-CASA")
    assert reponse.status_code == 200
    assert reponse.json()["nom"] == "Ziguinchor"


def test_lire_site_introuvable():
    reponse = client.get("/sites/INCONNU")
    assert reponse.status_code == 404
    assert reponse.json()["erreur"] == "Site introuvable"


def test_creer_site_sans_cle_refuse():
    payload = {"id": "SN-DAK", "nom": "Dakar", "pays": "Sénégal", "climat": "soudano-sahélien"}
    assert client.post("/sites", json=payload).status_code == 401


def test_creer_site_apiculteur_refuse():
    payload = {"id": "SN-DAK", "nom": "Dakar", "pays": "Sénégal", "climat": "soudano-sahélien"}
    assert client.post("/sites", json=payload, headers=HEADERS_APICULTEUR).status_code == 403


def test_creer_et_supprimer_site_admin():
    payload = {"id": "SN-DAK", "nom": "Dakar", "pays": "Sénégal", "climat": "soudano-sahélien"}
    r_create = client.post("/sites", json=payload, headers=HEADERS_ADMIN)
    assert r_create.status_code == 201
    assert r_create.json()["id"] == "SN-DAK"

    # Doublon -> 409
    assert client.post("/sites", json=payload, headers=HEADERS_ADMIN).status_code == 409

    # Suppression -> 204
    assert client.delete("/sites/SN-DAK", headers=HEADERS_ADMIN).status_code == 204
    assert client.get("/sites/SN-DAK").status_code == 404


def test_supprimer_site_avec_ruches_refuse():
    reponse = client.delete("/sites/SN-CASA", headers=HEADERS_ADMIN)
    assert reponse.status_code == 409
