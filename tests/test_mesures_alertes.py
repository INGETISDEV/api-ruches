import pytest

from datetime import datetime

from app.donnees import ALERTES
from app.erreurs import VariationTemperature
from app.modeles import Alerte, Mesure
from app.analyse import analyser_mesure
from tests.outils import client, mesure_valide


def test_variation_temperature_genere_une_alerte_de_fond():
    premiere = mesure_valide(horodatage="2027-03-14T08:00:00Z", temps_interne_c=30)
    seconde = mesure_valide(horodatage="2027-03-14T08:10:00Z", temps_interne_c=41.5)

    assert client.post("/mesures", json=premiere).status_code == 201
    reponse = client.post("/mesures", json=seconde)

    assert reponse.status_code == 201
    assert len(ALERTES) == 1
    assert ALERTES[0].type == "temperature"
    assert ALERTES[0].message == "La température a augmenté de 11.5 °C"


def test_variation_temperature_a_la_baisse_est_signalee():
    client.post(
        "/mesures",
        json=mesure_valide(horodatage="2027-03-14T08:00:00Z", temps_interne_c=30),
    )
    client.post(
        "/mesures",
        json=mesure_valide(horodatage="2027-03-14T08:10:00Z", temps_interne_c=19),
    )

    assert ALERTES[0].message == "La température a baissé de 11.0 °C"


def test_variation_exactement_egale_au_seuil_ne_declenche_pas_dalerte():
    client.post(
        "/mesures",
        json=mesure_valide(horodatage="2027-03-14T08:00:00Z", temps_interne_c=30),
    )
    client.post(
        "/mesures",
        json=mesure_valide(horodatage="2027-03-14T08:10:00Z", temps_interne_c=40),
    )

    assert ALERTES == []


def test_analyser_mesure_leve_exception_si_variation_superieure_au_seuil():
    client.post(
        "/mesures",
        json=mesure_valide(horodatage="2027-03-14T08:00:00Z", temps_interne_c=30),
    )
    client.post(
        "/mesures",
        json=mesure_valide(horodatage="2027-03-14T08:10:00Z", temps_interne_c=41),
    )
    mesure = Mesure(**mesure_valide(horodatage="2027-03-14T08:20:00Z", temps_interne_c=52))

    with pytest.raises(VariationTemperature):
        analyser_mesure(mesure)


def test_filtrer_alertes_par_type():
    client.post(
        "/mesures",
        json=mesure_valide(horodatage="2027-03-14T08:00:00Z", temps_interne_c=30),
    )
    client.post(
        "/mesures",
        json=mesure_valide(horodatage="2027-03-14T08:10:00Z", temps_interne_c=41),
    )
    ALERTES.append(
        Alerte(
            id_ruche="SN-CASA-014",
            type="essaimage possible",
            message="Chute de poids détectée",
            creee_le=datetime.now(),
        )
    )

    reponse = client.get("/alertes", params={"type": "temperature"})

    assert reponse.status_code == 200
    assert len(reponse.json()) == 1
    assert reponse.json()[0]["type"] == "temperature"


def test_site_introuvable_utilise_exception_dediee():
    reponse = client.delete("/sites/SN-INEX", headers={"X-Role": "admin"})

    assert reponse.status_code == 404
    assert reponse.json()["erreur"] == "site_introuvable"
