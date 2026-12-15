import asyncio
import json
import logging
from starlette.requests import Request

from app.erreurs import VariationTemperature, gerer_variation_temperature
from app.main import app
from tests.outils import client


def faire_mesure(heure: str, temp: float, poids: float = 34.0) -> dict:
    return {
        "id_ruche": "SN-CASA-014", "horodatage": f"2026-12-15T{heure}",
        "poids_kg": poids, "temps_interne_c": temp, "humidite": 60.0, "batterie_pct": 90,
    }


def test_temp_monte(caplog):
    with caplog.at_level(logging.WARNING, logger="queenBe"):
        assert client.post("/mesures", json=faire_mesure("14:00:00", 30.0)).status_code == 201
        assert client.post("/mesures", json=faire_mesure("14:10:00", 45.0)).status_code == 201

    alertes = client.get("/alertes").json()
    assert len(alertes) == 1 and alertes[0]["type"] == "temperature"
    assert "augmenté" in alertes[0]["message"] and "15.0" in alertes[0]["message"]
    assert "VariationTemperature" in caplog.text


def test_temp_baisse(caplog):
    with caplog.at_level(logging.WARNING, logger="queenBe"):
        assert client.post("/mesures", json=faire_mesure("14:00:00", 35.0)).status_code == 201
        assert client.post("/mesures", json=faire_mesure("14:10:00", 20.0)).status_code == 201

    alertes = client.get("/alertes").json()
    assert len(alertes) == 1 and alertes[0]["type"] == "temperature"
    assert "baissé" in alertes[0]["message"] and "15.0" in alertes[0]["message"]
    assert "VariationTemperature" in caplog.text


def test_temp_normale():
    assert client.post("/mesures", json=faire_mesure("14:00:00", 30.0)).status_code == 201
    assert client.post("/mesures", json=faire_mesure("14:10:00", 40.0)).status_code == 201
    assert client.get("/alertes").json() == []


def test_erreur_temp():
    assert VariationTemperature in app.exception_handlers
    req = Request({"type": "http", "method": "POST", "path": "/mesures", "headers": []})
    rep = asyncio.run(gerer_variation_temperature(req, VariationTemperature("SN-CASA-014", -12.5)))
    assert rep.status_code == 422
    assert json.loads(rep.body)["erreur"] == "variation_temperature"


def test_site_inconnu():
    r_del = client.delete("/sites/SN-INCONNU", headers={"X-Role": "admin"})
    r_sync = client.get("/sites/SN-INCONNU/synchronisation")
    assert r_del.status_code == 404 and r_del.json()["erreur"] == "site_introuvable"
    assert r_sync.status_code == 404 and r_sync.json()["erreur"] == "site_introuvable"


def test_filtre_temp():
    client.post("/mesures", json=faire_mesure("14:00:00", 30.0, poids=34.0))
    client.post("/mesures", json=faire_mesure("14:10:00", 32.0, poids=25.0))
    client.post("/mesures", json=faire_mesure("14:20:00", 45.0, poids=25.0))

    assert len(client.get("/alertes").json()) == 2
    temp = client.get("/alertes/temperature").json()
    assert len(temp) == 1 and temp[0]["type"] == "temperature"
    assert client.get("/alertes/temperature", params={"id_ruche": "SN-BIGN-001"}).json() == []
