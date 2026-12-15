from datetime import datetime
import logging

from app.donnees import ALERTES, mesure_precedente
from app.erreurs import VariationTemperatureAnormale
from app.modeles import Alerte, Mesure, TypeAlerte

journal = logging.getLogger("queenBe")

SEUIL_CHUTE_KG = 5
SEUIL_VARIATION_TEMP_C = 10


def verifier_poids(mesure: Mesure, precedente: Mesure):
    chute = precedente.poids_kg - mesure.poids_kg
    if chute > SEUIL_CHUTE_KG:
        alerte = Alerte(
            id_ruche=mesure.id_ruche,
            type=TypeAlerte.essaimage,
            message=f"Chute de poids de {chute:.1f} kg",
            creee_le=datetime.now(),
        )
        ALERTES.append(alerte)
        journal.info("Alerte %s créée pour %s", alerte.type.value, alerte.id_ruche)


def verifier_temperature(mesure: Mesure, precedente: Mesure):
    # Déclenche une erreur si la température varie de plus de 10 °C (hausse ou baisse).
    ecart = mesure.temp_interne_c - precedente.temp_interne_c
    if abs(ecart) > SEUIL_VARIATION_TEMP_C:
        raise VariationTemperatureAnormale(mesure.id_ruche, ecart)


def gerer_variation_temperature(exc: VariationTemperatureAnormale):
    # Gestion de l'erreur : on journalise et on crée une alerte de température.
    journal.warning("Variation de température anormale : %s", exc)
    alerte = Alerte(
        id_ruche=exc.id_ruche,
        type=TypeAlerte.temperature,
        message=f"Attention : la température de la ruche {exc.id_ruche} a {exc.sens} "
                f"de {abs(exc.ecart_c):.1f} °C depuis la dernière mesure",
        creee_le=datetime.now(),
    )
    ALERTES.append(alerte)


def analyser_mesure(mesure: Mesure):
    # Exécutée en tâche de fond (BackgroundTasks) après la réponse au capteur.
    try:
        precedente = mesure_precedente(mesure)
        if precedente is None:
            return

        verifier_poids(mesure, precedente)

        try:
            verifier_temperature(mesure, precedente)
        except VariationTemperatureAnormale as exc:
            gerer_variation_temperature(exc)
    except Exception:
        journal.exception("Echec de l'analyse de la mesure %s", mesure.id_ruche)
