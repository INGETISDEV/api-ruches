import pytest

from app_backend.analyse import verifier_variation_temperature
from app_backend.donnees import MESURES
from app_backend.erreurs import VariationTemperatureAnormale
from tests.outils import client, mesure_valide


def test_alerte_temperature_hausse():
    m1 = mesure_valide(horodatage="2027-03-14T08:00:00Z", temperature_c=30.0)
    m2 = mesure_valide(horodatage="2027-03-14T09:00:00Z", temperature_c=42.5)

    assert client.post("/mesures", json=m1).status_code == 201
    assert client.post("/mesures", json=m2).status_code == 201

    alertes = client.get("/alertes", params={"type_alerte": "temperature"}).json()
    assert len(alertes) == 1
    assert alertes[0]["type_alerte"] == "temperature"
    assert "augmenté" in alertes[0]["message"]
    assert "12.5 °C" in alertes[0]["message"]


def test_alerte_temperature_baisse():
    m1 = mesure_valide(horodatage="2027-03-14T08:00:00Z", temperature_c=35.0)
    m2 = mesure_valide(horodatage="2027-03-14T09:00:00Z", temperature_c=20.0)

    assert client.post("/mesures", json=m1).status_code == 201
    assert client.post("/mesures", json=m2).status_code == 201

    alertes = client.get("/alertes", params={"type_alerte": "temperature"}).json()
    assert len(alertes) == 1
    assert "baissé" in alertes[0]["message"]
    assert "15.0 °C" in alertes[0]["message"]


def test_pas_alerte_temperature_normale():
    m1 = mesure_valide(horodatage="2027-03-14T08:00:00Z", temperature_c=32.0)
    m2 = mesure_valide(horodatage="2027-03-14T09:00:00Z", temperature_c=35.0)

    assert client.post("/mesures", json=m1).status_code == 201
    assert client.post("/mesures", json=m2).status_code == 201

    alertes = client.get("/alertes", params={"type_alerte": "temperature"}).json()
    assert alertes == []


def test_filtre_alertes_temperature():
    m1 = mesure_valide(horodatage="2027-03-14T08:00:00Z", poids_kg=35.0, temperature_c=30.0)
    m2 = mesure_valide(horodatage="2027-03-14T09:00:00Z", poids_kg=28.0, temperature_c=45.0)

    assert client.post("/mesures", json=m1).status_code == 201
    assert client.post("/mesures", json=m2).status_code == 201

    toutes = client.get("/alertes").json()
    assert len(toutes) == 2

    seulement_temp = client.get("/alertes", params={"type_alerte": "temperature"}).json()
    assert len(seulement_temp) == 1
    assert seulement_temp[0]["type_alerte"] == "temperature"


def test_exception_variation_temperature():
    m1 = mesure_valide(horodatage="2027-03-14T08:00:00Z", temperature_c=30.0)
    m2 = mesure_valide(horodatage="2027-03-14T09:00:00Z", temperature_c=43.0)
    client.post("/mesures", json=m1)
    client.post("/mesures", json=m2)

    with pytest.raises(VariationTemperatureAnormale):
        verifier_variation_temperature(MESURES[-1], MESURES[-2])


def test_site_introuvable():
    reponse = client.get("/sites/INCONNU")
    assert reponse.status_code == 404
    assert reponse.json()["erreur"] == "Site introuvable"
