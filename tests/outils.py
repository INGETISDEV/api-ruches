from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def mesure_valide(**changements) -> dict:
    mesure = {
        "id_ruche": "SN-CASA-014",
        "horodatage": "2027-03-14T08:00:00Z",
        "poids_kg": 34.2,
        "temps_interne_c": 34.8,
        "humidite": 58,
        "batterie_pct": 91,
    }
    mesure.update(changements)
    return mesure


def ruche_valide(**changements) -> dict:
    ruche = {
        "id": "SN-CASA-099",
        "id_site": "SN-CASA",
        "cooperative": "Coop. Kassoumay",
        "latitude_ref": 12.5833,
        "longitude_ref": -16.2833,
        "statut": "active",
        "poids_kg": 35.3,
    }
    ruche.update(changements)
    return ruche