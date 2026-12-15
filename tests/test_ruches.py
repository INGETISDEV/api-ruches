from tests.outils import client
from app.donnees import RUCHES
from app.dependances import verifier_admin
from app.main import app

def test_lister_ruches():
    reponse = client.get("/ruches")

    assert reponse.status_code == 200
    assert len(reponse.json()) == len(RUCHES)

def test_filtrer_par_site():
    reponse = client.get("/ruches", params={"id_site":"SN-CASA"})

    assert reponse.status_code == 200
    assert len(reponse.json()) == len([r for r in RUCHES if r.id_site == "SN-CASA"])

def test_filtrer_par_id():
    reponse = client.get("/ruches/SN-CASA-014")

    assert reponse.status_code == 200
    assert reponse.json()["cooperative"] == "Coop. Kassoumay"

def test_creer_ruche():
    fiche = {
        "id": "SN-CASA-014", 
        "id_site": "SN-CASA", 
        "cooperative": "Coop. Kassoumay",
        "latitude_ref": 12.5833, 
        "longitude_ref": -16.2833, 
        "statut": "active", 
        "poids_kg": 34.2
    }

    reponse = client.post("/ruches", json=fiche)

    assert reponse.status_code == 201
    assert reponse.json["statut"] == "active"
    assert client.get("/ruches/SN-CASA-021").status_code == 200