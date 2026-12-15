from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)

def mesure_valide(**changements) -> dict:
    mesure = {
        "id_ruche": "SN-CASA-014",
        "horodatage": "2027-03-14T08:00:00Z",
        "poids_kg": 34.2,
        "temp_interne_c": 34.8,
        "humidite_pct": 58,
        "batterie_pct": 91,
    }
    mesure.update(changements)
    return mesure