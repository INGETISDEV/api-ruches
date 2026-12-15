from datetime import datetime

import pytest

from app.donnees import ALERTES
from app.erreurs import VariationTemperatureExcessive
from app.modeles import Alerte, Mesure
from app.analyse import verifier_variation_temperature
from tests.outils import client, mesure_valide


def envoyer_mesure(temperature: float, heure: int):
    contenu = mesure_valide(
        horodatage=f"2027-03-14T08:{heure:02d}:00Z",
        temps_interne_c=temperature,
    )
    return client.post("/mesures", json=contenu)


@pytest.mark.parametrize(
    ("temperature", "message"),
    [
        (46.0, "La température a augmenté de 11.2 °C."),
        (23.0, "La température a baissé de 11.8 °C."),
    ],
)
def test_variation_temperature_cree_une_alerte_en_tache_de_fond(temperature, message):
    assert envoyer_mesure(34.8, 0).status_code == 201
    reponse = envoyer_mesure(temperature, 1)

    assert reponse.status_code == 201
    assert len(ALERTES) == 1
    assert ALERTES[0].type == "temperature"
    assert ALERTES[0].message == message


def test_variation_de_dix_degres_ne_declenche_pas_d_alerte():
    envoyer_mesure(34.8, 0)
    envoyer_mesure(44.8, 1)

    assert not [alerte for alerte in ALERTES if alerte.type == "temperature"]


def test_exception_variation_temperature_depasse_seuil():
    mesure = Mesure(
        id_ruche="SN-CASA-014",
        horodatage=datetime.fromisoformat("2027-03-14T08:01:00+00:00"),
        poids_kg=34.2,
        temps_interne_c=46.0,
        humidite=58,
        batterie_pct=91,
    )

    with pytest.raises(VariationTemperatureExcessive) as erreur:
        verifier_variation_temperature(mesure, temperature_precedente=34.8)

    assert erreur.value.variation == pytest.approx(11.2)


def test_filtre_alertes_temperature():
    envoyer_mesure(34.8, 0)
    envoyer_mesure(46.0, 1)
    ALERTES.append(
        Alerte(
            id_ruche="SN-CASA-014",
            type="essaimage possible",
            message="Chute de poids de 6.0 kg",
            creee_le=datetime.now(),
        )
    )

    reponse = client.get("/alertes", params={"type": "temperature"})

    assert reponse.status_code == 200
    assert len(reponse.json()) == 1
    assert reponse.json()[0]["type"] == "temperature"
