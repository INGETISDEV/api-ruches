import logging
from datetime import datetime
from decimal import Decimal

from app.donnees import ALERTES
from app.erreurs import VariationTemperature
from app.modeles import Alerte, Mesure, TYPE_ALERTE_TEMPERATURE

journal = logging.getLogger("queenBe")

SEUIL_CHUTE_KG = 5
SEUIL_VARIATION_C = Decimal("10")


def verifier_temperature(mesure: Mesure, precedente: Mesure) -> None:
    variation = Decimal(str(mesure.temps_interne_c)) - Decimal(str(precedente.temps_interne_c))
    if abs(variation) > SEUIL_VARIATION_C:
        raise VariationTemperature(variation)


def analyser_mesure(mesure: Mesure, precedente: Mesure | None) -> None:
    if precedente is None:
        return

    try:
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
        verifier_temperature(mesure, precedente)
    except VariationTemperature as erreur:
        alerte = Alerte(
            id_ruche=mesure.id_ruche,
            type=TYPE_ALERTE_TEMPERATURE,
            message=str(erreur),
            creee_le=datetime.now(),
        )
        ALERTES.append(alerte)
        journal.warning("Ruche %s : %s", mesure.id_ruche, erreur)
    except Exception:
        journal.exception("Echec de l'analyse de la mesure %s", mesure.id_ruche)
