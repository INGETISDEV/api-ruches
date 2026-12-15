from datetime import datetime

import pytest

from app.donnees import ALERTES
from app.modeles import Alerte, TYPE_ALERTE_TEMPERATURE_QUEENBEE
from tests.outils import client, mesure_valide


def test_queenbee_preserve_l_alerte_existante_de_chute_de_poids():
    client.post(
        "/mesures",
        json=mesure_valide(
            horodatage="2027-03-14T08:00:00Z",
            poids_kg=34.2,
            temps_interne_c=20,
        ),
    )

    reponse_mesure_queenbee = client.post(
        "/mesures",
        json=mesure_valide(
            horodatage="2027-03-14T08:01:00Z",
            poids_kg=28.0,
            temps_interne_c=20,
        ),
    )

    assert reponse_mesure_queenbee.status_code == 201
    assert len(ALERTES) == 1
    assert ALERTES[0].type == "essaimage possible"
    assert ALERTES[0].message == "Chute de poids de 6.2 kg"


@pytest.mark.parametrize(
    ("temperature_queenbee_testee_c", "sens_variation_queenbee_attendu"),
    [(31.0, "augmenté"), (9.0, "baissé")],
)
def test_queenbee_alerte_variation_thermique_en_arriere_plan(
    temperature_queenbee_testee_c,
    sens_variation_queenbee_attendu,
):
    mesure_queenbee_initiale = mesure_valide(
        horodatage="2027-03-14T08:00:00Z",
        temps_interne_c=20,
    )
    mesure_queenbee_suivante = mesure_valide(
        horodatage="2027-03-14T08:01:00Z",
        temps_interne_c=temperature_queenbee_testee_c,
    )

    assert client.post("/mesures", json=mesure_queenbee_initiale).status_code == 201
    reponse_mesure_queenbee = client.post("/mesures", json=mesure_queenbee_suivante)

    assert reponse_mesure_queenbee.status_code == 201
    assert len(ALERTES) == 1
    assert ALERTES[0].type == TYPE_ALERTE_TEMPERATURE_QUEENBEE
    assert sens_variation_queenbee_attendu in ALERTES[0].message
    assert "11.0 °C" in ALERTES[0].message


@pytest.mark.parametrize("temperature_queenbee_testee_c", [30.0, 10.0])
def test_queenbee_seuil_exact_ne_declenche_pas_d_alerte(
    temperature_queenbee_testee_c,
):
    client.post(
        "/mesures",
        json=mesure_valide(
            horodatage="2027-03-14T08:00:00Z",
            temps_interne_c=20,
        ),
    )

    reponse_mesure_queenbee = client.post(
        "/mesures",
        json=mesure_valide(
            horodatage="2027-03-14T08:01:00Z",
            temps_interne_c=temperature_queenbee_testee_c,
        ),
    )

    assert reponse_mesure_queenbee.status_code == 201
    assert ALERTES == []


def test_queenbee_filtrer_les_alertes_par_temperature():
    ALERTES.extend(
        [
            Alerte(
                id_ruche="SN-CASA-014",
                type=TYPE_ALERTE_TEMPERATURE_QUEENBEE,
                message="La température a augmenté de 11.0 °C",
                creee_le=datetime.now(),
            ),
            Alerte(
                id_ruche="SN-CASA-014",
                type="essaimage possible",
                message="Chute de poids",
                creee_le=datetime.now(),
            ),
        ]
    )

    reponse_filtre_queenbee = client.get(
        "/alertes",
        params={"type": TYPE_ALERTE_TEMPERATURE_QUEENBEE},
    )

    assert reponse_filtre_queenbee.status_code == 200
    assert len(reponse_filtre_queenbee.json()) == 1
    assert (
        reponse_filtre_queenbee.json()[0]["type"]
        == TYPE_ALERTE_TEMPERATURE_QUEENBEE
    )


def test_queenbee_site_introuvable_est_une_erreur_geree():
    reponse_site_queenbee = client.delete(
        "/sites/SN-XXXX",
        headers={"X-Role": "admin"},
    )

    assert reponse_site_queenbee.status_code == 404
    assert reponse_site_queenbee.json()["erreur"] == "site_introuvable"
