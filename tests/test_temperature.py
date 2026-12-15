import pytest

from tests.outils import client, mesure_valide
from app.analyse import verifier_variation_temperature, creer_alerte_temperature
from app.erreurs import ErreurTemperature
from app.modeles import Mesure


# Petit outil : envoie deux mesures de la même ruche, une heure d'écart, avec deux températures
def envoyer_deux_mesures(temp_avant: float, temp_apres: float, id_ruche: str = "SN-CASA-014"):
    r1 = client.post("/mesures", json=mesure_valide(id_ruche=id_ruche, horodatage="2027-03-14T08:00:00Z", temps_interne_c=temp_avant))
    r2 = client.post("/mesures", json=mesure_valide(id_ruche=id_ruche, horodatage="2027-03-14T09:00:00Z", temps_interne_c=temp_apres))
    assert r1.status_code == 201  # la 1re mesure est acceptée
    assert r2.status_code == 201  # la 2e aussi : l'analyse se fait APRÈS la réponse (tâche de fond)


# ---------- QST 1 + QST 3 : l'erreur est bien levée au-delà de 10 °C ----------

def test_erreur_levee_si_hausse_de_plus_de_10_degres():
    avant = Mesure(**mesure_valide(temps_interne_c=34.0))
    apres = Mesure(**mesure_valide(temps_interne_c=46.0))  # +12 °C
    with pytest.raises(ErreurTemperature) as erreur:        # on s'attend à ce que l'exception soit levée
        verifier_variation_temperature(avant, apres)
    assert erreur.value.ecart_c == pytest.approx(12.0)      # l'écart est bien +12

def test_erreur_levee_si_baisse_de_plus_de_10_degres():
    avant = Mesure(**mesure_valide(temps_interne_c=34.0))
    apres = Mesure(**mesure_valide(temps_interne_c=20.0))  # -14 °C
    with pytest.raises(ErreurTemperature) as erreur:
        verifier_variation_temperature(avant, apres)
    assert erreur.value.ecart_c == pytest.approx(-14.0)     # l'écart est négatif : c'est une baisse

def test_pas_d_erreur_si_variation_de_10_degres_ou_moins():
    avant = Mesure(**mesure_valide(temps_interne_c=34.0))
    apres = Mesure(**mesure_valide(temps_interne_c=44.0))  # +10 °C pile : pas "plus de 10"
    verifier_variation_temperature(avant, apres)            # ne doit rien lever


# ---------- QST 1 + QST 2 : la tâche de fond crée l'alerte avec le bon message ----------

def test_alerte_creee_en_tache_de_fond_pour_une_hausse():
    envoyer_deux_mesures(34.0, 46.0)
    alertes = client.get("/alertes").json()
    assert len(alertes) == 1                                     # une seule alerte créée
    assert alertes[0]["type"] == "temperature"
    assert alertes[0]["id_ruche"] == "SN-CASA-014"
    assert "augmenté de 12.0 °C" in alertes[0]["message"]        # QST 2 : le message dit de combien

def test_alerte_creee_en_tache_de_fond_pour_une_baisse():
    envoyer_deux_mesures(34.0, 21.5)
    alertes = client.get("/alertes").json()
    assert len(alertes) == 1
    assert "baissé de 12.5 °C" in alertes[0]["message"]          # le sens (baisse) et l'écart sont précisés

def test_pas_d_alerte_si_temperature_stable():
    envoyer_deux_mesures(34.0, 36.0)                             # +2 °C : normal
    assert client.get("/alertes").json() == []                   # aucune alerte

def test_pas_d_alerte_sur_la_premiere_mesure():
    client.post("/mesures", json=mesure_valide(temps_interne_c=55.0))  # pas de mesure précédente à comparer
    assert client.get("/alertes").json() == []

def test_message_de_l_alerte():
    alerte = creer_alerte_temperature(ErreurTemperature("SN-CASA-014", 34.0, 46.0))
    assert alerte.message == "La température de la ruche SN-CASA-014 a augmenté de 12.0 °C (de 34.0 °C à 46.0 °C)"


# ---------- QST 3 : l'erreur est gérée, l'API ne plante pas ----------

def test_erreur_temperature_geree_sans_planter_l_api():
    envoyer_deux_mesures(34.0, 50.0)                             # grosse hausse : erreur levée puis gérée
    assert client.get("/").status_code == 200                    # l'API répond toujours
    assert client.get("/mesures/ruches/SN-CASA-014/mesures").status_code == 200  # et les mesures sont enregistrées


# ---------- QST 5 : filtre sur les alertes de température ----------

def test_filtre_alertes_temperature():
    # Une alerte de poids (chute de 10 kg) ET une alerte de température (+15 °C) sur la même mesure
    client.post("/mesures", json=mesure_valide(horodatage="2027-03-14T08:00:00Z", poids_kg=40, temps_interne_c=34.0))
    client.post("/mesures", json=mesure_valide(horodatage="2027-03-14T09:00:00Z", poids_kg=30, temps_interne_c=49.0))

    toutes = client.get("/alertes").json()
    assert len(toutes) == 2                                      # sans filtre : les deux alertes

    temperature = client.get("/alertes", params={"type": "temperature"}).json()
    assert len(temperature) == 1                                 # avec le filtre : seulement la température
    assert temperature[0]["type"] == "temperature"

def test_filtre_temperature_combine_avec_ruche():
    envoyer_deux_mesures(34.0, 46.0, id_ruche="SN-CASA-014")
    envoyer_deux_mesures(34.0, 46.0, id_ruche="CI-MAN-001")
    reponse = client.get("/alertes", params={"type": "temperature", "id_ruche": "CI-MAN-001"}).json()
    assert len(reponse) == 1                                     # les deux filtres se combinent
    assert reponse[0]["id_ruche"] == "CI-MAN-001"
