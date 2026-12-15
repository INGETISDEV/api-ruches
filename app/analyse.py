import logging
from datetime import datetime

from app.donnees import ALERTES, mesure_precedente
from app.erreurs import VariationTemperature
from app.modeles import Alerte, Mesure

journal = logging.getLogger("queenBe")

SEUIL_VARIATION_TEMPERATURE_C = 10


def analyser_mesure(mesure: Mesure) -> None:
    precedente = mesure_precedente(mesure)
    if precedente is None:
        return

    variation = mesure.temps_interne_c - precedente.temps_interne_c
    if abs(variation) > SEUIL_VARIATION_TEMPERATURE_C:
        raise VariationTemperature(mesure.id_ruche, variation)


def traiter_analyse_mesure(mesure: Mesure) -> None:
    try:
        analyser_mesure(mesure)
    except VariationTemperature as erreur:
        sens = "augmenté" if erreur.variation_c > 0 else "baissé"
        alerte = Alerte(
            id_ruche=erreur.id_ruche,
            type="temperature",
            message=f"La température a {sens} de {abs(erreur.variation_c):.1f} °C",
            creee_le=datetime.now(),
        )
        ALERTES.append(alerte)
        journal.error(
            "Variation de température de %.1f °C pour la ruche %s",
            erreur.variation_c,
            erreur.id_ruche,
        )

    