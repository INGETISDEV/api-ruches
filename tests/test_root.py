from tests.outils import client


def test_api_vivante():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {
        "statut": "API Marche bien"
    }
