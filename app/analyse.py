from datetime import datetime
import logging

from app.donnees import ALERTES, mesure_precedente
from app.modeles import Alerte, Mesure
from app.erreurs import ErreurTemperatureException

journal = logging.getLogger("queenbe")

SEUIL_CHUTE_KG = 5


def analyser_mesure(mesure: Mesure):
    try:
        precedente = mesure_precedente(mesure)
        if precedente is None:
            return
        chute = precedente.poids_kg - mesure.poids_kg
        if chute > SEUIL_CHUTE_KG:
            alerte = Alerte(
                id_ruche=mesure.id_ruche,
                type="essaimage possible",
                message=f"Chute de poids de {chute:.1f} kg",
                creee_le=datetime.now(),
            )
            ALERTES.append(alerte)
            print(f"NOTIFICATION ALERTE : {alerte.type} pour la ruche {alerte.id_ruche}")
            journal.info(f"NOTIFICATION ALERTE : {alerte.type} pour la ruche {alerte.id_ruche}")
    except Exception as e:
        journal.error(f"Erreur analyse mesure : {e}")


SEUIL_VARIATION_TEMP_C = 10

def variation_temperature_interne(mesure: Mesure):
    try:
        precedente = mesure_precedente(mesure)
        if precedente is None:
            return
        temp = mesure.temps_interne_c - precedente.temps_interne_c
        if abs(temp) > SEUIL_VARIATION_TEMP_C:
            alerte_temperature(mesure.id_ruche, temp)
            raise ErreurTemperatureException(mesure.id_ruche, temp)
    except ErreurTemperatureException as e:
        sens = "augmenté" if e.temp > 0 else "baissé"
        journal.warning(f"Erreur température pour la ruche {e.id_ruche} : a {sens} de {abs(e.temp):.1f} °C")
    except:
        journal.error(f"Erreur analyse mesure : {Exception}")


def alerte_temperature(id_ruche: str, temp: float):
    sens = "augmenté" if temp > 0 else "baissé"
    alerte = Alerte(
        id_ruche=id_ruche,
        type="variation de température interne anormale",
        message=f"La température a {sens} de {abs(temp):.1f} °C",
        creee_le=datetime.now(),
    )
    ALERTES.append(alerte)
    print(f"NOTIFICATION ALERTE : {alerte.type} pour la ruche {alerte.id_ruche}")
    journal.info(f"NOTIFICATION ALERTE : {alerte.type} pour la ruche {alerte.id_ruche}")
