from app.analyse import analyser_mesure
from app.donnees import ALERTES, MESURES
from app.modeles import Mesure
from tests.outils import client, mesure_valide


def test_premiere_mesure_sans_alerte():
    reponse = client.post("/mesures", json=mesure_valide(temps_interne_c=30))

    assert reponse.status_code == 201
    assert len(MESURES) == 1
    assert ALERTES == []


def test_hausse_temperature():
    client.post("/mesures", json=mesure_valide(temps_interne_c=30))
    reponse = client.post("/mesures", json=mesure_valide(
        horodatage="2027-03-14T09:00:00Z", temps_interne_c=41,
    ))

    assert reponse.status_code == 201
    assert len(MESURES) == 2
    assert len(ALERTES) == 1
    assert ALERTES[0].id_ruche == "SN-CASA-014"
    assert ALERTES[0].type == "temperature"
    assert ALERTES[0].message == "La température a augmenté de 11.0 °C"
    assert ALERTES[0].traitee is False


def test_baisse_temperature():
    client.post("/mesures", json=mesure_valide(temps_interne_c=30))
    reponse = client.post("/mesures", json=mesure_valide(
        horodatage="2027-03-14T09:00:00Z", temps_interne_c=19,
    ))

    assert reponse.status_code == 201
    assert len(ALERTES) == 1
    assert ALERTES[0].type == "temperature"
    assert ALERTES[0].message == "La température a baissé de 11.0 °C"


def test_hausse_exactement_dix_degres():
    client.post("/mesures", json=mesure_valide(temps_interne_c=30))
    reponse = client.post("/mesures", json=mesure_valide(
        horodatage="2027-03-14T09:00:00Z", temps_interne_c=40,
    ))

    assert reponse.status_code == 201
    assert ALERTES == []


def test_baisse_exactement_dix_degres():
    client.post("/mesures", json=mesure_valide(temps_interne_c=30))
    reponse = client.post("/mesures", json=mesure_valide(
        horodatage="2027-03-14T09:00:00Z", temps_interne_c=20,
    ))

    assert reponse.status_code == 201
    assert ALERTES == []


def test_petite_variation_temperature():
    client.post("/mesures", json=mesure_valide(temps_interne_c=30))
    reponse = client.post("/mesures", json=mesure_valide(
        horodatage="2027-03-14T09:00:00Z", temps_interne_c=35,
    ))

    assert reponse.status_code == 201
    assert ALERTES == []


def test_seuil_exact_avec_temperatures_decimales():
    client.post("/mesures", json=mesure_valide(temps_interne_c=9.1))
    reponse = client.post("/mesures", json=mesure_valide(
        horodatage="2027-03-14T09:00:00Z", temps_interne_c=19.1,
    ))

    assert reponse.status_code == 201
    assert ALERTES == []


def test_variation_decimale_superieure_a_dix():
    client.post("/mesures", json=mesure_valide(temps_interne_c=30))
    reponse = client.post("/mesures", json=mesure_valide(
        horodatage="2027-03-14T09:00:00Z", temps_interne_c=40.1,
    ))

    assert reponse.status_code == 201
    assert len(ALERTES) == 1
    assert ALERTES[0].message == "La température a augmenté de 10.1 °C"


def test_mesures_de_ruches_differentes():
    client.post("/mesures", json=mesure_valide(temps_interne_c=10))
    reponse = client.post("/mesures", json=mesure_valide(
        id_ruche="SN-CASA-015", temps_interne_c=50,
    ))

    assert reponse.status_code == 201
    assert ALERTES == []


def test_analyse_apres_arrivee_autres_mesures():
    MESURES.append(Mesure(**mesure_valide(temps_interne_c=20)))
    MESURES.append(Mesure(**mesure_valide(
        horodatage="2027-03-14T09:00:00Z", temps_interne_c=31,
    )))
    MESURES.append(Mesure(**mesure_valide(
        horodatage="2027-03-14T10:00:00Z", temps_interne_c=32,
    )))

    analyser_mesure(MESURES[0])
    assert ALERTES == []
    analyser_mesure(MESURES[1])
    analyser_mesure(MESURES[2])

    assert len(ALERTES) == 1
    assert ALERTES[0].message == "La température a augmenté de 11.0 °C"


def test_alertes_poids_et_temperature():
    client.post("/mesures", json=mesure_valide(temps_interne_c=30, poids_kg=40))
    reponse = client.post("/mesures", json=mesure_valide(
        horodatage="2027-03-14T09:00:00Z", temps_interne_c=41, poids_kg=30,
    ))

    assert reponse.status_code == 201
    assert len(ALERTES) == 2
    assert ALERTES[0].type == "essaimage possible"
    assert ALERTES[1].type == "temperature"


def test_mesure_rejouee_sans_nouvelle_alerte():
    client.post("/mesures", json=mesure_valide(temps_interne_c=30))
    mesure = mesure_valide(horodatage="2027-03-14T09:00:00Z", temps_interne_c=41)
    assert client.post("/mesures", json=mesure).status_code == 201

    reponse = client.post("/mesures", json=mesure)

    assert reponse.status_code == 409
    assert reponse.json()["erreur"] == "trame_rejouee"
    assert len(MESURES) == 2
    assert len(ALERTES) == 1


def test_mesure_ruche_inconnue():
    reponse = client.post("/mesures", json=mesure_valide(id_ruche="SN-CASA-999"))

    assert reponse.status_code == 404
    assert reponse.json()["erreur"] == "ruche_introuvable"
    assert MESURES == []
    assert ALERTES == []
