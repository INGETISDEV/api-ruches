from tests.outils import client


def test_racine():
    reponse = client.get("/")
    assert reponse.status_code == 200
    assert reponse.json() == {"message": "Bienvenue sur l'API Ruches"}


def test_health():
    reponse = client.get("/health")
    assert reponse.status_code == 200
    assert reponse.json() == {"status": "Healthy"}
