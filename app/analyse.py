from datetime import datetime

from app.donnees import ALERTES, mesure_precedente
from app.modeles import Alerte, Mesure
import logging



journal = logging.getLogger("queenbe")

SEUIL_CHUTE_KG = 5



def analyser_mesure(mesure: Mesure):
    try:
        precedente = mesure_precedente(mesure)
        if precedente is None:
            return
        chute = precedente.poids - mesure.poids
        if chute > SEUIL_CHUTE_KG:
            alerte = Alerte(
                id_ruche= mesure.ruche_id,
                type= "esstimage possible",
                message= f"Chute de {chute:.2f} kg",
                creee_le = datetime.now(),
            )
            ALERTES.append(alerte)
            print(f"NOTIFICATION ALERTE : {alerte.type} pour la ruche {alerte.id_ruche}")
            journal.info(f"NOTIFICATION ALERTE : {alerte.type} pour la ruche {alerte.id_ruche}")
    except Exception as e:
        journal.error(f"Erreur analyse mesure : {e}")

    