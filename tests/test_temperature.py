from datetime import datetime, timedelta
from fastapi.testclient import TestClient

from app.main import app
from app.donnees import ALERTES, MESURES
from app.modeles import Alerte

client = TestClient(app)


def _vider():
    ALERTES.clear()
    MESURES.clear()


def _mesure(id_ruche="SN-CASA-014", temperature=30.0, poids=30.0, horodatage=None):
    return {
        "id_ruche": id_ruche,
        "horodatage": (horodatage or datetime.now()).isoformat(),
        "poids_kg": poids,
        "temps_interne_c": temperature,
        "humidite": 50.0,
        "batterie_pct": 80,
    }


def test_premiere_mesure_pas_d_alerte():
    _vider()
    r = client.post("/mesures", json=_mesure())
    assert r.status_code == 201
    assert len(ALERTES) == 0


def test_variation_superieure_a_10_declenche_alerte():
    _vider()
    t0 = datetime.now()
    client.post("/mesures", json=_mesure(temperature=30.0, horodatage=t0))
    client.post("/mesures", json=_mesure(temperature=45.0, horodatage=t0 + timedelta(seconds=1)))
    alertes_temp = [a for a in ALERTES if a.type == "temperature"]
    assert len(alertes_temp) == 1
    assert "augmenté" in alertes_temp[0].message
    assert "15.0" in alertes_temp[0].message


def test_variation_inferieure_a_10_pas_d_alerte():
    _vider()
    t0 = datetime.now()
    client.post("/mesures", json=_mesure(temperature=30.0, horodatage=t0))
    client.post("/mesures", json=_mesure(temperature=38.0, horodatage=t0 + timedelta(seconds=1)))
    assert len([a for a in ALERTES if a.type == "temperature"]) == 0


def test_filtre_alertes_temperature():
    _vider()
    ALERTES.append(Alerte(
        id_ruche="SN-CASA-014",
        type="temperature",
        message="m1",
        creee_le=datetime.now(),
    ))
    ALERTES.append(Alerte(
        id_ruche="SN-CASA-014",
        type="essaimage possible",
        message="m2",
        creee_le=datetime.now(),
    ))
    r = client.get("/alertes?type=temperature")
    assert r.status_code == 200
    data = r.json()
    assert len(data) == 1
    assert data[0]["type"] == "temperature"


def test_site_introuvable():
    r = client.get("/sites/INEXISTANT")
    assert r.status_code == 404
    data = r.json()
    assert data["erreur"] == "site_introuvable"
    assert "INEXISTANT" in data["message"]