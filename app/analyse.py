
from datetime import datetime
import logging

from app.donnees import ALERTES, mesure_precedente
from app.modeles import Alerte, Mesure
from app.erreurs import TemperatureAnormale

journal = logging.getLogger("queenBe")

SEUIL_CHUTE_KG = 5
SEUIL_TEMPERATURE = 10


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

        variation = mesure.temps_interne_c - precedente.temps_interne_c

        if abs(variation) > SEUIL_TEMPERATURE:
            raise TemperatureAnormale(mesure.id_ruche, variation)

    except TemperatureAnormale as erreur:
        if erreur.variation > 0:
            message = f"Température augmentée de {erreur.variation:.1f} °C"
        else:
            message = f"Température baissée de {abs(erreur.variation):.1f} °C"

        alerte = Alerte(
            id_ruche=erreur.id_ruche,
            type="temperature",
            message=message,
            creee_le=datetime.now(),
        )
        ALERTES.append(alerte)
        journal.warning(message)

    except Exception:
        journal.exception("Echec de l'analyse de la mesure %s", mesure.id_ruche)
