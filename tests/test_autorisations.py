from tests.outils import client


def nouvelle_ruche(id_ruche="SN-CASA-021"):
    return {
        "id": id_ruche,
        "id_site": "SN-CASA",
        "cooperative": "Coop. Kassoumay",
        "latitude_ref": 12.587,
        "longitude_ref": -16.281,
        "statut": "active",
        "poids_kg": 12.5,
    }


def nouveau_site(id_site="SN-TEST"):
    return {"id": id_site, "nom": "Test", "pays": "Sénégal", "climat": "tropical"}


def test_creation_ruche_refuse_sans_role():
    reponse = client.post("/ruches", json=nouvelle_ruche())

    assert reponse.status_code == 403


def test_creation_ruche_refuse_a_admin():
    reponse = client.post("/ruches", json=nouvelle_ruche(), headers={"X-Role": "admin"})

    assert reponse.status_code == 403


def test_creation_ruche_autorisee_a_apiculteur():
    reponse = client.post(
        "/ruches",
        json=nouvelle_ruche(),
        headers={"X-Role": "apiculteur"},
    )

    assert reponse.status_code == 201


def test_creation_site_refuse_a_apiculteur():
    reponse = client.post(
        "/sites",
        json=nouveau_site(),
        headers={"X-Role": "apiculteur"},
    )

    assert reponse.status_code == 403


def test_creation_site_autorisee_a_admin():
    reponse = client.post("/sites", json=nouveau_site(), headers={"X-Role": "admin"})

    assert reponse.status_code == 201


def test_suppression_site_refusee_sans_role():
    reponse = client.delete("/sites/SN-CASA")

    assert reponse.status_code == 403


def test_suppression_site_autorisee_a_admin():
    reponse = client.delete("/sites/SN-CASA", headers={"X-Role": "admin"})

    assert reponse.status_code == 204


def test_site_introuvable_utilise_exception_et_reponse_404():
    reponse = client.delete("/sites/SN-XXXX", headers={"X-Role": "admin"})

    assert reponse.status_code == 404
    assert reponse.json()["erreur"] == "site_introuvable"
