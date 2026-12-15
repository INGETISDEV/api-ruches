from datetime import datetime
import logging

from app.donnees import ALERTES, mesure_precedente
from app.modeles import Alerte, Mesure
from app.erreurs import VariationTemperature

journal = logging.getLogger("queenBe")

SEUIL_CHUTE_KG = 5
SEUIL_VARIATION_TEMP_C = 10
def verifier_temperature(mesure: Mesure, precedente: Mesure):
    variation = mesure.temps_interne_c - precedente.temps_interne_c
    if abs(variation) > SEUIL_VARIATION_TEMP_C:
        raise VariationTemperature(mesure.id_ruche, variation)


def creer_alerte_temperature(erreur: VariationTemperature):
    if erreur.variation > 0:
        sens = "augmenté"
    else:
        sens = "baissé"
    alerte = Alerte(
        id_ruche=erreur.id_ruche,
        type="temperature",
        message=f"La température a {sens} de {abs(erreur.variation):.1f} °C",
        creee_le=datetime.now(),
    )
    ALERTES.append(alerte)
    journal.warning("Alerte température pour %s : %s", alerte.id_ruche, alerte.message)
def analyser_mesure(mesure: Mesure):
    try:
        precedente = mesure_precedente(mesure)
        if precedente is None:
            return
        
        try:
            verifier_temperature(mesure, precedente)
        except VariationTemperature as erreur:
            creer_alerte_temperature(erreur)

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

    