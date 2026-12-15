import asyncio
from decimal import Decimal

import pytest
from fastapi import BackgroundTasks

from app.analyse import verifier_temperature
from app.donnees import ALERTES
from app.erreurs import VariationTemperature
from app.modeles import Mesure
from app.routeurs.mesures import recevoir_mesure
from tests.outils import client, mesure_valide


def envoyer_mesure(heure, temperature, **champs):
    reponse = client.post("/mesures", json=mesure_valide(
        horodatage=f"2027-03-14T{heure}:00:00Z",
        temps_interne_c=temperature,
        **champs,
    ))
    assert reponse.status_code == 201


@pytest.mark.parametrize(("initiale", "finale", "message"), [
    (24.5, 37, "La température a augmenté de 12,5 °C"),
    (37, 24.5, "La température a baissé de 12,5 °C"),
])
def test_alerte_temperature(initiale, finale, message):
    envoyer_mesure("08", initiale)
    assert client.get("/alertes").json() == []
    envoyer_mesure("09", finale)

    alertes = client.get("/alertes", params={"type": "temperature"}).json()
    assert len(alertes) == 1
    assert alertes[0]["id_ruche"] == "SN-CASA-014"
    assert alertes[0]["message"] == message


@pytest.mark.parametrize(("initiale", "finale"), [(8.1, 18.1), (18.1, 8.1), (26, 34)])
def test_aucune_alerte_au_seuil_ou_en_dessous(initiale, finale):
    envoyer_mesure("08", initiale)
    envoyer_mesure("09", finale)
    assert client.get("/alertes").json() == []


def test_exception_variation_temperature():
    precedente = Mesure(**mesure_valide(temps_interne_c=40))
    mesure = Mesure(**mesure_valide(temps_interne_c=27.5))
    with pytest.raises(VariationTemperature) as erreur:
        verifier_temperature(mesure, precedente)
    assert erreur.value.variation == Decimal("-12.5")


def test_filtrer_alertes_par_type_et_par_ruche():
    envoyer_mesure("08", 25)
    envoyer_mesure("08", 55, id_ruche="SN-CASA-015")
    assert client.get("/alertes").json() == []
    envoyer_mesure("09", 37, poids_kg=25)
    envoyer_mesure("09", 40, id_ruche="SN-CASA-015")

    toutes = client.get("/alertes").json()
    assert sorted(alerte["type"] for alerte in toutes) == [
        "essaimage possible", "temperature", "temperature",
    ]
    reponse = client.get("/alertes", params={"type": "temperature", "id_ruche": "SN-CASA-014"})
    assert reponse.status_code == 200
    assert [(alerte["type"], alerte["id_ruche"]) for alerte in reponse.json()] == [
        ("temperature", "SN-CASA-014"),
    ]


@pytest.mark.parametrize(("methode", "url"), [
    ("DELETE", "/sites/SN-XXXX"),
    ("GET", "/sites/SN-XXXX/synchronisation"),
])
def test_site_introuvable(methode, url):
    reponse = client.request(methode, url, headers={"X-Role": "admin"})
    assert reponse.status_code == 404
    assert reponse.json() == {
        "erreur": "site_introuvable",
        "message": "Le site SN-XXXX n'existe pas",
    }


def test_analyse_differee():
    envoyer_mesure("08", 25)
    mesure = Mesure(**mesure_valide(
        horodatage="2027-03-14T09:00:00Z",
        temps_interne_c=39,
    ))
    taches = BackgroundTasks()

    assert asyncio.run(recevoir_mesure(mesure, taches)) == mesure
    assert ALERTES == []

    asyncio.run(taches())
    assert [alerte.message for alerte in ALERTES] == [
        "La température a augmenté de 14 °C",
    ]
