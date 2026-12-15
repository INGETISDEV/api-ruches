from app import donnees
from app.analyse import analyser_mesure
from app.modeles import Mesure
from tests.outils import client, mesure_valide


def envoyer_mesure(**changements):
    reponse = client.post("/mesures", json=mesure_valide(**changements))
    assert reponse.status_code == 201
    return reponse


def test_premiere_mesure_ne_declenche_pas_dalerte_temperature():
    envoyer_mesure()

    assert [a for a in donnees.ALERTES if a.type == "variation_temperature"] == []


def test_temperature_augmentee_de_plus_de_10_degres_cree_une_alerte():
    envoyer_mesure(horodatage="2027-03-14T08:00:00Z", temps_interne_c=30.0)
    envoyer_mesure(horodatage="2027-03-14T09:00:00Z", temps_interne_c=42.0)

    alerte = next(a for a in donnees.ALERTES if a.type == "variation_temperature")
    assert alerte.id_ruche == "SN-CASA-014"
    assert "augmenté de 12.0 °C" in alerte.message


def test_temperature_baissee_de_plus_de_10_degres_cree_une_alerte():
    envoyer_mesure(horodatage="2027-03-14T08:00:00Z", temps_interne_c=40.0)
    envoyer_mesure(horodatage="2027-03-14T09:00:00Z", temps_interne_c=25.0)

    alerte = next(a for a in donnees.ALERTES if a.type == "variation_temperature")
    assert "baissé de 15.0 °C" in alerte.message


def test_variation_exactement_10_degres_ne_cree_pas_dalerte():
    envoyer_mesure(horodatage="2027-03-14T08:00:00Z", temps_interne_c=30.0)
    envoyer_mesure(horodatage="2027-03-14T09:00:00Z", temps_interne_c=40.0)

    assert [a for a in donnees.ALERTES if a.type == "variation_temperature"] == []


def test_filtre_alertes_temperature():
    envoyer_mesure(horodatage="2027-03-14T08:00:00Z", temps_interne_c=20.0)
    envoyer_mesure(horodatage="2027-03-14T09:00:00Z", temps_interne_c=35.0)

    reponse = client.get("/alertes", params={"type": "variation_temperature"})

    assert reponse.status_code == 200
    assert len(reponse.json()) == 1
    assert reponse.json()[0]["type"] == "variation_temperature"


def test_analyse_temperature_en_tache_de_fond_peut_etre_appelee_directement():
    premiere = Mesure.model_validate(mesure_valide(
        horodatage="2027-03-14T08:00:00Z",
        temps_interne_c=18.0,
    ))
    seconde = Mesure.model_validate(mesure_valide(
        horodatage="2027-03-14T09:00:00Z",
        temps_interne_c=31.0,
    ))
    donnees.MESURES.extend([premiere, seconde])

    analyser_mesure(seconde)

    alertes = [a for a in donnees.ALERTES if a.type == "variation_temperature"]
    assert len(alertes) == 1


def test_ruche_inconnue_mesure():
    reponse = client.post("/mesures", json=mesure_valide(id_ruche="SN-CASA-999"))

    assert reponse.status_code == 404
    assert reponse.json()["erreur"] == "ruche_introuvable"


def test_trame_rejouee():
    mesure = mesure_valide(horodatage="2027-03-14T10:00:00Z")
    assert client.post("/mesures", json=mesure).status_code == 201

    reponse = client.post("/mesures", json=mesure)

    assert reponse.status_code == 409
    assert reponse.json()["erreur"] == "trame_rejouee"
