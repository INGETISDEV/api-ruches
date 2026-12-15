"""Client de test, données et fonctions utilitaires pour tester l'API."""

from fastapi.testclient import TestClient

from app_backend.main import app

client = TestClient(app)

HEADERS_ADMIN = {"X-API-Key": "cle-admin-secret"}
HEADERS_APICULTEUR = {"X-API-Key": "cle-apiculteur-secret"}


def mesure_valide(**changements) -> dict:
    """Crée un payload JSON valide pour POST /mesures avec champs modifiables."""
    mesure = {
        "id_ruche": "SN-CASA-014",
        "horodatage": "2027-03-14T08:00:00Z",
        "temperature_c": 34.8,
        "humidite_pct": 58.0,
        "poids_kg": 34.2,
        "batterie_pct": 91,
        "frequence_hz": 245.0,
    }
    mesure.update(changements)
    return mesure


# Jeux de données prêts à l'emploi
MESURE_VALIDE = mesure_valide()
MESURE_CHUTE_POIDS = mesure_valide(horodatage="2027-03-14T09:00:00Z", poids_kg=27.5)
MESURE_STABLE = mesure_valide(horodatage="2027-03-14T09:00:00Z", poids_kg=33.5)
MESURE_RUCHE_INCONNUE = mesure_valide(id_ruche="SN-CASA-999")
MESURE_INVALIDE = mesure_valide(temperature_c=99.0, humidite_pct=150.0, poids_kg=-5.0, batterie_pct=120)
