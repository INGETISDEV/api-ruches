from tests.outils import client, mesure_valide


def test_lister_toutes_les_alertes():
    client.post("/mesures", json=mesure_valide(temps_interne_c=30, poids_kg=40))
    client.post("/mesures", json=mesure_valide(
        horodatage="2027-03-14T09:00:00Z", temps_interne_c=41, poids_kg=30,
    ))

    reponse = client.get("/alertes")

    assert reponse.status_code == 200
    assert len(reponse.json()) == 2


def test_filtrer_alertes_temperature():
    client.post("/mesures", json=mesure_valide(temps_interne_c=30, poids_kg=40))
    client.post("/mesures", json=mesure_valide(
        horodatage="2027-03-14T09:00:00Z", temps_interne_c=41, poids_kg=30,
    ))

    reponse = client.get("/alertes", params={"type": "temperature"})

    assert reponse.status_code == 200
    assert len(reponse.json()) == 1
    assert reponse.json()[0]["type"] == "temperature"
    assert len(client.get("/alertes").json()) == 2


def test_filtrer_alertes_par_ruche():
    client.post("/mesures", json=mesure_valide(temps_interne_c=30))
    client.post("/mesures", json=mesure_valide(
        horodatage="2027-03-14T09:00:00Z", temps_interne_c=41,
    ))
    client.post("/mesures", json=mesure_valide(id_ruche="SN-CASA-015", temps_interne_c=30))
    client.post("/mesures", json=mesure_valide(
        id_ruche="SN-CASA-015", horodatage="2027-03-14T09:00:00Z", temps_interne_c=19,
    ))

    reponse = client.get("/alertes", params={"id_ruche": "SN-CASA-014"})

    assert reponse.status_code == 200
    assert len(reponse.json()) == 1
    assert reponse.json()[0]["id_ruche"] == "SN-CASA-014"


def test_filtrer_temperature_et_ruche():
    client.post("/mesures", json=mesure_valide(temps_interne_c=30, poids_kg=40))
    client.post("/mesures", json=mesure_valide(
        horodatage="2027-03-14T09:00:00Z", temps_interne_c=41, poids_kg=30,
    ))
    client.post("/mesures", json=mesure_valide(id_ruche="SN-CASA-015", temps_interne_c=30))
    client.post("/mesures", json=mesure_valide(
        id_ruche="SN-CASA-015", horodatage="2027-03-14T09:00:00Z", temps_interne_c=19,
    ))

    reponse = client.get("/alertes", params={"type": "temperature", "id_ruche": "SN-CASA-014"})

    assert reponse.status_code == 200
    assert len(reponse.json()) == 1
    assert reponse.json()[0]["type"] == "temperature"
    assert reponse.json()[0]["id_ruche"] == "SN-CASA-014"


def test_filtrer_type_inconnu():
    client.post("/mesures", json=mesure_valide(temps_interne_c=30))
    client.post("/mesures", json=mesure_valide(
        horodatage="2027-03-14T09:00:00Z", temps_interne_c=41,
    ))

    reponse = client.get("/alertes", params={"type": "inconnu"})

    assert reponse.status_code == 200
    assert reponse.json() == []
