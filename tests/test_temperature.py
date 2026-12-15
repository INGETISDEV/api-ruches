import pytest

from app.analyse import analyser_mesure
from app.donnees import ALERTES, MESURES
from app.erreurs import VariationTemperature
from app.modeles import Alerte, Mesure
from tests.outils import client


def mesure(id_ruche: str, horodatage: str, temperature: float) -> Mesure:
    return Mesure(
        id_ruche=id_ruche,
        horodatage=horodatage,
        poids_kg=30,
        temps_interne_c=temperature,
        humidite=55,
        batterie_pct=90,
    )


def test_alerte_temperature_augmente():
    premiere = mesure("SN-CASA-014", "2027-03-14T08:00:00Z", 30)
    seconde = mesure("SN-CASA-014", "2027-03-14T09:00:00Z", 42)

    reponse_1 = client.post("/mesures", json=premiere.model_dump(mode="json"))
    reponse_2 = client.post("/mesures", json=seconde.model_dump(mode="json"))

    assert reponse_1.status_code == 201
    assert reponse_2.status_code == 201
    assert ALERTES[-1].type == "variation_temperature"
    assert "augmenté de 12.0 °C" in ALERTES[-1].message


def test_alerte_temperature_baisse():
    premiere = mesure("SN-CASA-014", "2027-03-14T10:00:00Z", 42)
    seconde = mesure("SN-CASA-014", "2027-03-14T11:00:00Z", 30)
    MESURES.extend([premiere, seconde])

    with pytest.raises(VariationTemperature):
        analyser_mesure(seconde)

    assert ALERTES[-1].type == "variation_temperature"
    assert "baissé de 12.0 °C" in ALERTES[-1].message


def test_filtrer_alertes_temperature():
    ALERTES.append(Alerte(
        id_ruche="SN-CASA-014",
        type="variation_temperature",
        message="La température a augmenté de 12.0 °C",
        creee_le="2027-03-14T12:00:00Z",
    ))

    reponse = client.get("/alertes", params={"temperature": "true"})

    assert reponse.status_code == 200
    assert len(reponse.json()) == 1


def test_site_introuvable():
    reponse = client.delete(
        "/sites/SN-XXXX",
        headers={"X-Role": "admin"},
    )

    assert reponse.status_code == 404
    assert reponse.json()["erreur"] == "site_introuvable"
