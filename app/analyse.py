from datetime import datetime
import logging

from app.donnees import ALERTES, mesure_precedente
from app.modeles import Alerte, Mesure
from app.erreurs import VariationTemperature

journal = logging.getLogger("queenBe")

SEUIL_CHUTE_KG = 5

def analyser_mesure(mesure: Mesure, lever_exception: bool = True):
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

        variation = mesure.temps_interne_c - precedente.temps_interne_c
        if abs(variation) > 10:
            if variation > 0:
                message = f"La température a augmenté de {variation:.1f} °C"
            else:
                message = f"La température a baissé de {abs(variation):.1f} °C"
            alerte = Alerte(
                id_ruche=mesure.id_ruche,
                type="variation_temperature",
                message=message,
                creee_le=datetime.now(),
            )
            ALERTES.append(alerte)
            journal.warning(message)
            if lever_exception:
                raise VariationTemperature(mesure.id_ruche, variation)
    except VariationTemperature:
        if lever_exception:
            raise
    except Exception:
        journal.exception("Echec de l'analyse de la mesure %s", mesure.id_ruche)

    