from datetime import datetime
import logging

from app.donnees import ALERTES, ERREURS_TEMPERATURE, mesure_precedente
from app.erreurs import VariationTemperatureErreur
from app.modeles import Alerte, Mesure

# === J2 ===
journal = logging.getLogger("queenBe")

SEUIL_CHUTE_KG = 5
SEUIL_VARIATION_TEMP_C = 10.0


def verifier_variation_temperature(mesure: Mesure, precedente: Mesure):
    variation = round(mesure.temps_interne_c - precedente.temps_interne_c, 1)
    if abs(variation) > SEUIL_VARIATION_TEMP_C:
        if variation > 0:
            message = f"Température augmentée de {variation:.1f} °C sur la ruche {mesure.id_ruche}"
        else:
            message = f"Température baissée de {abs(variation):.1f} °C sur la ruche {mesure.id_ruche}"

        alerte = Alerte(
            id_ruche=mesure.id_ruche,
            type="temperature",
            message=message,
            creee_le=datetime.now(),
        )
        ALERTES.append(alerte)
        journal.info("Alerte %s créée pour %s : %s", alerte.type, alerte.id_ruche, alerte.message)

        try:
            raise VariationTemperatureErreur(mesure.id_ruche, variation, message)
        except VariationTemperatureErreur as exc:
            ERREURS_TEMPERATURE.append(
                {
                    "id_ruche": exc.id_ruche,
                    "variation_c": exc.variation_c,
                    "message": exc.message,
                }
            )
            journal.warning("Erreur de variation de température déclenchée: %s", exc.message)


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

        verifier_variation_temperature(mesure, precedente)
    except Exception:
        journal.exception("Echec de l'analyse de la mesure %s", mesure.id_ruche)
