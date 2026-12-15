from datetime import datetime
import logging

from app.donnees import ALERTES, mesure_precedente
from app.modeles import Alerte, Mesure
from app.erreurs import VariationTemperatureExcessive

journal = logging.getLogger("queenBe")

SEUIL_CHUTE_KG = 5
SEUIL_VARIATION_TEMPERATURE_C = 10

def verifier_variation_temperature(mesure: Mesure, temperature_precedente: float) -> float:
    variation = mesure.temps_interne_c - temperature_precedente
    if abs(variation) > SEUIL_VARIATION_TEMPERATURE_C:
        raise VariationTemperatureExcessive(mesure.id_ruche, variation)
    return variation

def analyser_mesure(mesure: Mesure):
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

    try:
        verifier_variation_temperature(mesure, precedente.temps_interne_c)
    except VariationTemperatureExcessive as erreur:
        sens = "augmenté" if erreur.variation > 0 else "baissé"
        alerte = Alerte(
            id_ruche=erreur.id_ruche,
            type="temperature",
            message=f"La température a {sens} de {abs(erreur.variation):.1f} °C.",
            creee_le=datetime.now(),
        )
        ALERTES.append(alerte)
        journal.warning("%s; alerte créée pour %s", erreur, erreur.id_ruche)

    