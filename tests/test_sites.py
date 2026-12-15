from tests.outils import client

SITE_TEST = {"id": "SN-TEST", "nom": "Test", "pays": "Sénégal", "climat": "soudano-sahélien"}


# ---------- TP 14/12 - QST 2 : seul l'administrateur crée et supprime un site ----------

def test_creer_site_admin():
    reponse = client.post("/sites", json=SITE_TEST, headers={"X-Role": "admin"})
    assert reponse.status_code == 201                       # l'admin peut créer
    assert reponse.json()["id"] == "SN-TEST"

def test_creer_site_refuse_sans_admin():
    assert client.post("/sites", json=SITE_TEST).status_code == 403                                    # sans rôle
    assert client.post("/sites", json=SITE_TEST, headers={"X-Role": "apiculteur"}).status_code == 403  # apiculteur

def test_supprimer_site_admin():
    reponse = client.delete("/sites/SN-KOLD", headers={"X-Role": "admin"})
    assert reponse.status_code == 204                       # supprimé
    noms = [site["id"] for site in client.get("/sites").json()]
    assert "SN-KOLD" not in noms                            # il n'apparaît plus dans la liste

def test_supprimer_site_refuse_apiculteur():
    assert client.delete("/sites/SN-KOLD", headers={"X-Role": "apiculteur"}).status_code == 403


# ---------- 15/12 - QST 4 : exception SiteIntrouvable ----------

def test_supprimer_site_introuvable():
    reponse = client.delete("/sites/XX-NOPE", headers={"X-Role": "admin"})
    assert reponse.status_code == 404                       # le gestionnaire renvoie 404
    assert reponse.json()["erreur"] == "site_introuvable"   # avec notre format JSON
    assert "XX-NOPE" in reponse.json()["message"]           # et l'id du site dans le message

def test_synchroniser_site_introuvable():
    reponse = client.get("/sites/XX-NOPE/synchronisation")
    assert reponse.status_code == 404
    assert reponse.json()["erreur"] == "site_introuvable"
