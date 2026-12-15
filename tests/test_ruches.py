from app_backend.donnees import RUCHES
from tests.outils import HEADERS_ADMIN, HEADERS_APICULTEUR, client


def test_lister_ruches():
    reponse = client.get("/ruches")
    assert reponse.status_code == 200
    assert len(reponse.json()) == len(RUCHES)


def test_filtrer_par_site():
    reponse = client.get("/ruches", params={"id_site": "SN-CASA"})
    assert reponse.status_code == 200
    assert len(reponse.json()) == len([r for r in RUCHES if r.id_site == "SN-CASA"])


def test_filtrer_par_id():
    reponse = client.get("/ruches/SN-CASA-014")
    assert reponse.status_code == 200
    assert reponse.json()["cooperative"] == "Coop. Kassoumay"


def test_ruche_inconnue():
    reponse = client.get("/ruches/SN-CASA-058")
    assert reponse.status_code == 404
    assert reponse.json()["erreur"] == "Ruche introuvable"


def test_creer_ruche():
    fiche = {
        "id": "SN-CASA-021",
        "id_site": "SN-CASA",
        "cooperative": "Coop. Kassoumay",
        "latitude_ref": 12.5870,
        "longitude_ref": -16.2810,
        "statut": "active",
        "poids_kg": 12.5,
    }
    reponse = client.post("/ruches", json=fiche, headers=HEADERS_APICULTEUR)
    assert reponse.status_code == 201
    assert reponse.json()["statut"] == "active"
    assert client.get("/ruches/SN-CASA-021").status_code == 200


def test_creer_ruche_sans_role():
    fiche = {
        "id": "SN-CASA-021",
        "id_site": "SN-CASA",
        "cooperative": "Coop. Kassoumay",
        "latitude_ref": 12.5870,
        "longitude_ref": -16.2810,
        "statut": "active",
        "poids_kg": 12.5,
    }
    reponse = client.post("/ruches", json=fiche)
    assert reponse.status_code == 401


def test_creer_ruche_role_admin_refuse():
    fiche = {
        "id": "SN-CASA-021",
        "id_site": "SN-CASA",
        "cooperative": "Coop. Kassoumay",
        "latitude_ref": 12.5870,
        "longitude_ref": -16.2810,
        "statut": "active",
        "poids_kg": 12.5,
    }
    reponse = client.post("/ruches", json=fiche, headers=HEADERS_ADMIN)
    assert reponse.status_code == 403


def test_creer_ruche_poids_negatif():
    fiche = {
        "id": "SN-CASA-021",
        "id_site": "SN-CASA",
        "cooperative": "Coop. Kassoumay",
        "latitude_ref": 12.5870,
        "longitude_ref": -16.2810,
        "statut": "active",
        "poids_kg": -12.5,
    }
    reponse = client.post("/ruches", json=fiche, headers=HEADERS_APICULTEUR)
    assert reponse.status_code == 422


def test_modifier_statut_ruche():
    reponse = client.put("/ruches/SN-CASA-014", json={"statut": "maintenance"})
    assert reponse.status_code == 200
    assert reponse.json()["statut"] == "maintenance"


def test_stats_ruches():
    reponse = client.get("/ruches/stats")
    assert reponse.status_code == 200
    assert reponse.json()["nombre_ruches"] == len(RUCHES)


def test_suppression_sans_role():
    reponse = client.delete("/ruches/CI-MAN-001")
    assert reponse.status_code == 401


def test_suppression_role_admin_refuse():
    reponse = client.delete("/ruches/CI-MAN-001", headers=HEADERS_ADMIN)
    assert reponse.status_code == 403


def test_suppression_role_apiculteur_inexistant():
    reponse = client.delete("/ruches/CI-MAN-010", headers=HEADERS_APICULTEUR)
    assert reponse.status_code == 404


def test_suppression_role_apiculteur_existant():
    reponse = client.delete("/ruches/CI-MAN-001", headers=HEADERS_APICULTEUR)
    assert reponse.status_code == 204
