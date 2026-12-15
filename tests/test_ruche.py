from tests.outils import ruche_valide, client, mesure_valide
from app.donnees import RUCHES
from app.dependances import verifier_admin
from app.main import app



def test_lister_ruches():
    response = client.get("/ruches")
    assert response.status_code == 200
    assert len(response.json()) == len(RUCHES)



def test_filtrer_par_site():
    response = client.get("/ruches", params={"id_site": "SN-CASA"})
    assert response.status_code == 200
    assert len(response.json()) == len([r for r in RUCHES if r.id_site == "SN-CASA"])

def test_filtrer_par_id():
    response = client.get("/ruches/SN-CASA-014")
    assert response.status_code == 200
    assert response.json()["cooperative"]=="Coop. Kassoumay"


def tester_ruche_inconnue():
    response = client.get("/ruches/XX")
    assert response.status_code == 404
    assert response.json()["erreur"]=="Ruche_introuvable"
    



def test_creer_ruche():
    fiche = ruche_valide()
    reponse = client.post("/ruches", json=fiche, headers={"X-Role": "Apiculteur"})
    assert reponse.status_code == 201
    assert reponse.json()["statut"] == "active"
    assert client.get(f"/ruches/{fiche['id']}").status_code == 200


def test_suppresion_sans_role():
    response = client.delete("/ruches/SN-CASA-014")
    assert response.status_code == 403

def test_suppresion_role_apiculteur():
    response = client.delete("/ruches/SN-CASA-014", headers={"X-Role": "Apiculteur"})
    assert response.status_code == 403



def test_suppresion_role_admin():
    response = client.delete("/ruches/CI-MAN-001", headers={"X-Role": "admin"})
    assert response.status_code == 204
