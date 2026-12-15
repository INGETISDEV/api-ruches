from datetime import datetime
import logging

from app.donnees import ALERTES, mesure_precedente
from app.modeles import Alerte, Mesure

journal = logging.getLogger("queenBe")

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
            journal.info("Alerte %s créée pour %s", alerte.type, alerte.id_ruche)
    except Exception:
        journal.exception("Echec de l'analyse de la mesure %s", mesure.id_ruche)

    