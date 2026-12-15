from datetime import datetime
import logging

from app.donnees import ALERTES, mesure_precedente
from app.erreurs import ErreurTemperature
from app.modeles import Alerte, Mesure

journal = logging.getLogger("queenBe")

SEUIL_CHUTE_KG = 5
SEUIL_VARIATION_TEMPERATURE_C = 10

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

        variation = mesure.temps_interne_c - precedente.temps_interne_c
        if mesure.temps_interne_c > precedente.temps_interne_c + SEUIL_VARIATION_TEMPERATURE_C:
            raise ErreurTemperature(mesure.id_ruche, variation)
        if precedente.temps_interne_c > mesure.temps_interne_c + SEUIL_VARIATION_TEMPERATURE_C:
            raise ErreurTemperature(mesure.id_ruche, variation)

    except ErreurTemperature as exc:
        if exc.variation > 0:
            message = f"La température a augmenté de {exc.variation:.1f} °C"
        else:
            message = f"La température a baissé de {-exc.variation:.1f} °C"

        alerte = Alerte(
            id_ruche=exc.id_ruche,
            type="temperature",
            message=message,
            creee_le=datetime.now(),
        )
        ALERTES.append(alerte)
        journal.warning("Erreur de température pour %s : %s", exc.id_ruche, message)
    except Exception:
        journal.exception("Echec de l'analyse de la mesure %s", mesure.id_ruche)
