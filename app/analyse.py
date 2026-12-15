from datetime import datetime
import logging

from app.donnees import ALERTES, mesure_precedente
from app.modeles import Alerte, Mesure
from app.erreurs import VariationTemperature

journal = logging.getLogger("queenBe")

SEUIL_CHUTE_KG = 5
SEUIL_VARIATION_TEMP_C = 10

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

        variation_temperature = mesure.temps_interne_c - precedente.temps_interne_c
        if abs(variation_temperature) > SEUIL_VARIATION_TEMP_C:
            if variation_temperature > 0:
                message = f"La température a augmenté de {variation_temperature:.1f} °C"
            else:
                baisse = abs(variation_temperature)
                message = f"La température a baissé de {baisse:.1f} °C"

            alerte = Alerte(
                id_ruche=mesure.id_ruche,
                type="variation_temperature",
                message=message,
                creee_le=datetime.now(),
            )
            ALERTES.append(alerte)
            raise VariationTemperature(
                mesure.id_ruche,
                precedente.temps_interne_c,
                mesure.temps_interne_c,
            )
    except VariationTemperature as exc:
        journal.warning(
            "Variation de température détectée pour la ruche %s: %.1f °C -> %.1f °C",
            exc.id_ruche,
            exc.temperature_precedente,
            exc.temperature_actuelle,
        )
    except Exception:
        journal.exception("Echec de l'analyse de la mesure %s", mesure.id_ruche)

    