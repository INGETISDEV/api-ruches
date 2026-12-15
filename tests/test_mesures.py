from tests.outils import (
    MESURE_CHUTE_POIDS,
    MESURE_INVALIDE,
    MESURE_RUCHE_INCONNUE,
    MESURE_STABLE,
    MESURE_VALIDE,
    client,
)


def test_creer_et_lister_mesures():
    r_post = client.post("/mesures", json=MESURE_VALIDE)
    assert r_post.status_code == 201
    assert r_post.json()["id_ruche"] == "SN-CASA-014"

    r_list = client.get("/mesures", params={"id_ruche": "SN-CASA-014"})
    assert r_list.status_code == 200
    assert len(r_list.json()) == 1

    r_derniere = client.get("/ruches/SN-CASA-014/mesures/derniere")
    assert r_derniere.status_code == 200
    assert r_derniere.json()["poids_kg"] == MESURE_VALIDE["poids_kg"]


def test_trame_rejouee_409():
    assert client.post("/mesures", json=MESURE_VALIDE).status_code == 201
    r_doublon = client.post("/mesures", json=MESURE_VALIDE)
    assert r_doublon.status_code == 409
    assert r_doublon.json()["erreur"] == "Trame rejouée"


def test_mesure_ruche_inconnue_404():
    reponse = client.post("/mesures", json=MESURE_RUCHE_INCONNUE)
    assert reponse.status_code == 404
    assert reponse.json()["erreur"] == "Ruche introuvable"


def test_mesure_invalide_422():
    reponse = client.post("/mesures", json=MESURE_INVALIDE)
    assert reponse.status_code == 422


def test_alerte_essaimage_chute_poids():
    assert client.post("/mesures", json=MESURE_VALIDE).status_code == 201
    assert client.post("/mesures", json=MESURE_CHUTE_POIDS).status_code == 201

    alertes = client.get("/alertes", params={"id_ruche": "SN-CASA-014"}).json()
    assert len(alertes) == 1
    assert alertes[0]["type_alerte"] == "essaimage possible"


def test_pas_d_alerte_si_poids_stable():
    assert client.post("/mesures", json=MESURE_VALIDE).status_code == 201
    assert client.post("/mesures", json=MESURE_STABLE).status_code == 201

    alertes = client.get("/alertes", params={"id_ruche": "SN-CASA-014"}).json()
    assert alertes == []
