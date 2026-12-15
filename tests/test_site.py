from tests.outils import client


def test_site_introuvable():
    response = client.delete("/sites/XX", headers={"X-Role": "admin"})
    assert response.status_code == 404
    assert response.json() == {
        "erreur": "Site_introuvable",
        "message": "le site XX n'a pas été trouvé",
    }



