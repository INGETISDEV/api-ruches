from tests.outils import client, mesure_valide







def test_variation_temperature():
    client.post("/mesures", json=mesure_valide(temps_interne_c=35.0, horodatage="2027-03-14T08:00:00Z"))
    client.post("/mesures", json=mesure_valide(temps_interne_c=24.0, horodatage="2027-03-14T09:00:00Z"))

    alertes = client.get("/alertes").json()
    assert len(alertes) == 1
    assert alertes[0]["type"] == "variation de température interne anormale"


def test_variation_temperature_baisse():
    client.post("/mesures", json=mesure_valide(temps_interne_c=35.0, horodatage="2027-03-14T08:00:00Z"))
    client.post("/mesures", json=mesure_valide(temps_interne_c=24.0, horodatage="2027-03-14T09:00:00Z"))
    alertes = client.get("/alertes").json()
    assert len(alertes) == 1
    assert "baissé de 11.0 °C" in alertes[0]["message"]


def test_variation_temperature_hausse():
    client.post("/mesures", json=mesure_valide(temps_interne_c=35.0, horodatage="2027-03-14T08:00:00Z"))
    client.post("/mesures", json=mesure_valide(temps_interne_c=47.5, horodatage="2027-03-14T09:00:00Z"))

    alertes = client.get("/alertes").json()
    assert len(alertes) == 1
    assert "augmenté de 12.5 °C" in alertes[0]["message"]


def test_erreur_temperature():
    client.post("/mesures", json=mesure_valide(temps_interne_c=35.0, horodatage="2027-03-14T08:00:00Z"))
    client.post("/mesures", json=mesure_valide(temps_interne_c=24.0, horodatage="2027-03-14T09:00:00Z"))
    assert "Erreur température pour la ruche SN-CASA-014 : a baissé de 11.0 °C" 