from app import donnees
from app.modeles import Alerte
from tests.outils import client


def mesure_j2(**changements) -> dict:
    mesure = {
        "id_ruche": "SN-CASA-014",
        "horodatage": "2027-03-14T08:00:00Z",
        "poids_kg": 34.2,
        "temps_interne_c": 24.0,
        "humidite": 58.0,
        "batterie_pct": 91,
    }
    mesure.update(changements)
    return mesure


def test_variation_temperature_hausse_et_baisse_en_tache_de_fond():
    donnees.ERREURS_TEMPERATURE.clear()

    # 1. Mesure initiale (24.0 °C) -> pas d'alerte
    r1 = client.post("/mesures", json=mesure_j2(horodatage="2027-03-14T08:00:00Z", temps_interne_c=24.0))
    assert r1.status_code == 201
    assert len(donnees.ALERTES) == 0

    # 2. Hausse de +12.0 °C (> 10 °C) -> alerte + erreur enregistrée en tâche de fond
    r2 = client.post("/mesures", json=mesure_j2(horodatage="2027-03-14T08:15:00Z", temps_interne_c=36.0))
    assert r2.status_code == 201
    assert len(donnees.ALERTES) == 1
    assert donnees.ALERTES[0].type == "temperature"
    assert "augmentée de 12.0 °C" in donnees.ALERTES[0].message
    assert len(donnees.ERREURS_TEMPERATURE) == 1
    assert donnees.ERREURS_TEMPERATURE[0]["variation_c"] == 12.0

    # 3. Baisse de -15.0 °C (> 10 °C) -> seconde alerte précisant la baisse
    r3 = client.post("/mesures", json=mesure_j2(horodatage="2027-03-14T08:30:00Z", temps_interne_c=21.0))
    assert r3.status_code == 201
    assert len(donnees.ALERTES) == 2
    assert "baissée de 15.0 °C" in donnees.ALERTES[1].message
    assert len(donnees.ERREURS_TEMPERATURE) == 2


def test_variation_temperature_inferieure_seuil_sans_alerte():
    donnees.ERREURS_TEMPERATURE.clear()

    client.post("/mesures", json=mesure_j2(horodatage="2027-03-14T09:00:00Z", temps_interne_c=25.0))
    client.post("/mesures", json=mesure_j2(horodatage="2027-03-14T09:15:00Z", temps_interne_c=34.5))

    assert len(donnees.ALERTES) == 0
    assert len(donnees.ERREURS_TEMPERATURE) == 0


def test_site_introuvable_sur_suppression_et_synchronisation():
    rep_del = client.delete("/sites/XX-NOPE", headers={"X-Role": "admin"})
    assert rep_del.status_code == 404
    assert rep_del.json()["erreur"] == "site_introuvable"

    rep_sync = client.get("/sites/XX-NOPE/synchronisation")
    assert rep_sync.status_code == 404
    assert rep_sync.json()["erreur"] == "site_introuvable"


def test_filtre_alertes_temperature():
    donnees.ALERTES.append(
        Alerte(
            id_ruche="SN-CASA-014",
            type="temperature",
            message="Température augmentée de 11.5 °C sur la ruche SN-CASA-014",
            creee_le="2027-03-14T10:00:00Z",
        )
    )
    donnees.ALERTES.append(
        Alerte(
            id_ruche="SN-CASA-014",
            type="essaimage possible",
            message="Chute de poids de 6.0 kg",
            creee_le="2027-03-14T10:05:00Z",
        )
    )

    rep_type = client.get("/alertes", params={"type": "temperature"})
    assert rep_type.status_code == 200
    assert len(rep_type.json()) == 1
    assert rep_type.json()[0]["type"] == "temperature"

    rep_bool = client.get("/alertes", params={"uniquement_temperature": True})
    assert rep_bool.status_code == 200
    assert len(rep_bool.json()) == 1
    assert rep_bool.json()[0]["type"] == "temperature"
