import pytest

from tests.outils import client
from app.analyse import verifier_temperature
from app.erreurs import VariationTemperature
from app.modeles import Mesure


def envoyer_mesure(heure: str, temperature: float, poids: float = 34):
    return client.post("/mesures", json={
        "id_ruche": "SN-CASA-014",
        "horodatage": f"2026-12-15T{heure}:00",
        "poids_kg": poids,
        "temps_interne_c": temperature,
        "humidite": 60,
        "batterie_pct": 90,
    })


def fabriquer_mesure(temperature: float) -> Mesure:
    return Mesure(id_ruche="SN-CASA-014", horodatage="2026-12-15T10:00:00",
                  poids_kg=34, temps_interne_c=temperature, humidite=60, batterie_pct=90)


# Q3 : l'exception est bien levée
def test_exception_variation_temperature():
    with pytest.raises(VariationTemperature):
        verifier_temperature(fabriquer_mesure(45), fabriquer_mesure(30))


# Q1 + Q2 : hausse de plus de 10 °C -> alerte
def test_hausse_temperature_cree_alerte():
    envoyer_mesure("10:00", 30)
    reponse = envoyer_mesure("11:00", 45)
    assert reponse.status_code == 201

    alertes = client.get("/alertes").json()
    assert len(alertes) == 1
    assert alertes[0]["type"] == "temperature"
    assert alertes[0]["message"] == "La température a augmenté de 15.0 °C"


# Q1 + Q2 : baisse de plus de 10 °C -> alerte
def test_baisse_temperature_cree_alerte():
    envoyer_mesure("10:00", 35)
    envoyer_mesure("11:00", 20)

    alertes = client.get("/alertes").json()
    assert len(alertes) == 1
    assert alertes[0]["message"] == "La température a baissé de 15.0 °C"


# Q1 : petite variation -> pas d'alerte
def test_petite_variation_pas_d_alerte():
    envoyer_mesure("10:00", 30)
    envoyer_mesure("11:00", 35)
    assert client.get("/alertes").json() == []


# Q1 : exactement 10 °C -> pas d'alerte ("plus de 10")
def test_variation_de_10_pas_d_alerte():
    envoyer_mesure("10:00", 30)
    envoyer_mesure("11:00", 40)
    assert client.get("/alertes").json() == []


# Q5 : le filtre ne garde que les alertes de température
def test_filtre_alertes_temperature():
    envoyer_mesure("10:00", 30, poids=34)
    envoyer_mesure("11:00", 45, poids=34)   # alerte temperature
    envoyer_mesure("12:00", 45, poids=25)   # alerte essaimage possible

    assert len(client.get("/alertes").json()) == 2

    reponse = client.get("/alertes", params={"type_alerte": "temperature"})
    assert reponse.status_code == 200
    assert len(reponse.json()) == 1
    assert reponse.json()[0]["type"] == "temperature"


# Q4 : site introuvable -> 404 avec notre exception
def test_site_introuvable():
    reponse = client.delete("/sites/XX-FAUX")
    assert reponse.status_code == 404
    assert reponse.json()["erreur"] == "site_introuvable"


# Q4 : contre-test, un site existant est supprimé
def test_supprimer_site_existant():
    reponse = client.delete("/sites/SN-KOLD")
    assert reponse.status_code == 204