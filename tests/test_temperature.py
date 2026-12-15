import pytest

from app.analyse import verifier_temperature
from app.erreurs import VariationTemperatureAnormale
from app.modeles import Mesure
from tests.outils import client, mesure_valide

def envoyer(heure: str, temperature: float):
    reponse = client.post(
        "/mesures",
        json=mesure_valide(horodatage=f"2027-03-14T{heure}:00Z", temp_interne_c=temperature),
    )
    assert reponse.status_code == 201
    return reponse

def alertes_temperature():
    return client.get("/alertes", params={"type": "temperature"}).json()

def test_variation_superieure_a_10_declenche_erreur():
    avant = Mesure(**mesure_valide(temp_interne_c=34.0))
    apres = Mesure(**mesure_valide(horodatage="2027-03-14T09:00:00Z", temp_interne_c=45.5))
    with pytest.raises(VariationTemperatureAnormale) as erreur:
        verifier_temperature(avant, apres)
    assert erreur.value.variation == pytest.approx(11.5)

def test_variation_de_10_ne_declenche_pas_erreur():
    avant = Mesure(**mesure_valide(temp_interne_c=34.0))
    apres = Mesure(**mesure_valide(horodatage="2027-03-14T09:00:00Z", temp_interne_c=44.0))
    verifier_temperature(avant, apres)

def test_hausse_de_temperature_cree_une_alerte():
    envoyer("08:00", 34.0)
    reponse = envoyer("09:00", 46.0)

    assert reponse.status_code == 201
    alertes = alertes_temperature()
    assert len(alertes) == 1
    assert alertes[0]["id_ruche"] == "SN-CASA-014"
    assert "augmenté de 12.0 °C" in alertes[0]["message"]

def test_baisse_de_temperature_cree_une_alerte():
    envoyer("08:00", 35.0)
    envoyer("09:00", 20.0)

    alertes = alertes_temperature()
    assert len(alertes) == 1
    assert "baissé de 15.0 °C" in alertes[0]["message"]

def test_petite_variation_pas_d_alerte():
    envoyer("08:00", 34.0)
    envoyer("09:00", 38.0)

    assert alertes_temperature() == []

def test_premiere_mesure_pas_d_alerte():
    envoyer("08:00", 34.0)

    assert alertes_temperature() == []

def test_filtre_alertes_temperature():
    client.post("/mesures", json=mesure_valide(poids_kg=40, temp_interne_c=34.0))
    client.post("/mesures", json=mesure_valide(horodatage="2027-03-14T09:00:00Z",
                                               poids_kg=30, temp_interne_c=46.0))

    assert len(client.get("/alertes").json()) == 2
    alertes = alertes_temperature()
    assert len(alertes) == 1
    assert alertes[0]["type"] == "temperature"
