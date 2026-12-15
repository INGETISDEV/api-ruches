from datetime import datetime
import logging

from app.donnees import ALERTES, mesure_precedente
from app.erreurs import VariationThermiqueQueenBeeExcessive
from app.modeles import Alerte, Mesure, TYPE_ALERTE_TEMPERATURE_QUEENBEE

journal = logging.getLogger("queenBe")

SEUIL_QUEENBEE_VARIATION_THERMIQUE_C = 10

def analyser_variation_thermique_queenbee(mesure_queenbee: Mesure):
    mesure_queenbee_precedente = mesure_precedente(mesure_queenbee)
    if mesure_queenbee_precedente is None:
        return

    temperature_queenbee_avant_c = mesure_queenbee_precedente.temps_interne_c
    temperature_queenbee_apres_c = mesure_queenbee.temps_interne_c

    try:
        if (
            abs(temperature_queenbee_apres_c - temperature_queenbee_avant_c)
            > SEUIL_QUEENBEE_VARIATION_THERMIQUE_C
        ):
            raise VariationThermiqueQueenBeeExcessive(
                mesure_queenbee.id_ruche,
                temperature_queenbee_avant_c,
                temperature_queenbee_apres_c,
            )
    except VariationThermiqueQueenBeeExcessive as erreur_queenbee:
        sens_variation_queenbee = (
            "augmenté" if erreur_queenbee.variation_temperature_c > 0 else "baissé"
        )
        alerte_temperature_queenbee = Alerte(
            id_ruche=mesure_queenbee.id_ruche,
            type=TYPE_ALERTE_TEMPERATURE_QUEENBEE,
            message=(
                f"La température a {sens_variation_queenbee} de "
                f"{abs(erreur_queenbee.variation_temperature_c):.1f} °C"
            ),
            creee_le=datetime.now(),
        )
        ALERTES.append(alerte_temperature_queenbee)
        journal.warning(
            "Variation de température détectée pour %s: %+.1f °C",
            erreur_queenbee.identifiant_ruche,
            erreur_queenbee.variation_temperature_c,
        )