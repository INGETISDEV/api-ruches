from datetime import datetime
import logging

from app.donnees import ALERTES, mesure_precedente
from app.erreurs import VariationTemperatureAnormale
from app.modeles import Alerte, Mesure

journal = logging.getLogger("queenBe")

SEUIL_CHUTE_KG = 5
SEUIL_VARIATION_TEMP_C = 10

def verifier_poids(precedente: Mesure, mesure: Mesure):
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

def verifier_temperature(precedente: Mesure, mesure: Mesure):
    variation = mesure.temp_interne_c - precedente.temp_interne_c
    if abs(variation) > SEUIL_VARIATION_TEMP_C:
        raise VariationTemperatureAnormale(
            mesure.id_ruche, precedente.temp_interne_c, mesure.temp_interne_c
        )

def creer_alerte_temperature(exc: VariationTemperatureAnormale):
    sens = "augmenté" if exc.variation > 0 else "baissé"
    alerte = Alerte(
        id_ruche=exc.id_ruche,
        type="temperature",
        message=(
            f"La température a {sens} de {abs(exc.variation):.1f} °C "
            f"({exc.ancienne:.1f} °C -> {exc.nouvelle:.1f} °C)"
        ),
        creee_le=datetime.now(),
    )
    ALERTES.append(alerte)
    return alerte

def analyser_mesure(mesure: Mesure):
    try:
        precedente = mesure_precedente(mesure)
        if precedente is None:
            return

        verifier_poids(precedente, mesure)

        try:
            verifier_temperature(precedente, mesure)
        except VariationTemperatureAnormale as exc:
            alerte = creer_alerte_temperature(exc)
            journal.warning("Variation de température anormale : %s", alerte.message)
    except Exception:
        journal.exception("Echec de l'analyse de la mesure %s", mesure.id_ruche)
