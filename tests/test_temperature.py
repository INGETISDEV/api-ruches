import pytest

from app.analyse import verifier_temperature
from app.erreurs import VariationTemperatureAnormale
from app.modeles import Mesure
from tests.outils import client, mesure_valide


def envoyer_deux_mesures(temp_1: float, temp_2: float, id_ruche: str = "SN-CASA-014"):
    r1 = client.post("/mesures", json=mesure_valide(
        id_ruche=id_ruche, horodatage="2027-03-14T08:00:00Z", temp_interne_c=temp_1))
    r2 = client.post("/mesures", json=mesure_valide(
        id_ruche=id_ruche, horodatage="2027-03-14T09:00:00Z", temp_interne_c=temp_2))
    assert r1.status_code == 201
    assert r2.status_code == 201


def alertes_temperature():
    return [a for a in client.get("/alertes").json() if a["type"] == "temperature"]


# --- 1 & 3 : l'exception est levée au-delà de 10 °C ---

def test_exception_levee_si_hausse_superieure_a_10():
    avant = Mesure(**mesure_valide(temp_interne_c=30))
    apres = Mesure(**mesure_valide(temp_interne_c=42.5))
    with pytest.raises(VariationTemperatureAnormale) as erreur:
        verifier_temperature(apres, avant)
    assert erreur.value.ecart_c == pytest.approx(12.5)
    assert erreur.value.sens == "augmenté"


def test_exception_levee_si_baisse_superieure_a_10():
    avant = Mesure(**mesure_valide(temp_interne_c=35))
    apres = Mesure(**mesure_valide(temp_interne_c=20))
    with pytest.raises(VariationTemperatureAnormale) as erreur:
        verifier_temperature(apres, avant)
    assert erreur.value.ecart_c == pytest.approx(-15)
    assert erreur.value.sens == "baissé"


@pytest.mark.parametrize("nouvelle_temp", [35, 44.9, 45, 25])
def test_pas_d_exception_si_variation_au_plus_10(nouvelle_temp):
    avant = Mesure(**mesure_valide(temp_interne_c=35))
    apres = Mesure(**mesure_valide(temp_interne_c=nouvelle_temp))
    verifier_temperature(apres, avant)  # ne lève rien


# --- 1 & 2 : en tâche de fond, via l'API, une alerte est créée ---

def test_alerte_creee_si_temperature_augmente():
    envoyer_deux_mesures(30, 42)
    alertes = alertes_temperature()
    assert len(alertes) == 1
    assert alertes[0]["id_ruche"] == "SN-CASA-014"
    assert "augmenté de 12.0 °C" in alertes[0]["message"]


def test_alerte_creee_si_temperature_baisse():
    envoyer_deux_mesures(35, 22.5)
    alertes = alertes_temperature()
    assert len(alertes) == 1
    assert "baissé de 12.5 °C" in alertes[0]["message"]


def test_pas_d_alerte_si_variation_normale():
    envoyer_deux_mesures(34, 38)
    assert alertes_temperature() == []


def test_pas_d_alerte_pour_la_premiere_mesure():
    r = client.post("/mesures", json=mesure_valide(temp_interne_c=50))
    assert r.status_code == 201
    assert alertes_temperature() == []


def test_reponse_capteur_non_bloquee_par_l_erreur():
    # L'erreur est gérée dans la tâche de fond : le capteur reçoit bien 201.
    client.post("/mesures", json=mesure_valide(horodatage="2027-03-14T08:00:00Z", temp_interne_c=20))
    r = client.post("/mesures", json=mesure_valide(horodatage="2027-03-14T09:00:00Z", temp_interne_c=55))
    assert r.status_code == 201
    assert r.json()["temp_interne_c"] == 55


def test_compare_avec_la_mesure_de_la_meme_ruche():
    client.post("/mesures", json=mesure_valide(
        id_ruche="SN-CASA-014", horodatage="2027-03-14T08:00:00Z", temp_interne_c=20))
    client.post("/mesures", json=mesure_valide(
        id_ruche="SN-CASA-015", horodatage="2027-03-14T09:00:00Z", temp_interne_c=50))
    assert alertes_temperature() == []
