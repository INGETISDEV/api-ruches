from datetime import datetime, timezone

from app_backend.donnees import ALERTES, mesure_precedente
from app_backend.erreurs import VariationTemperatureAnormale, journal
from app_backend.models import Alerte, MesureResponse

SEUIL_CHUTE_KG = 5.0
SEUIL_VARIATION_TEMP_C = 10.0


def verifier_variation_temperature(mesure: MesureResponse, precedente: MesureResponse) -> None:
    variation = mesure.temperature_c - precedente.temperature_c
    if abs(variation) > SEUIL_VARIATION_TEMP_C:
        raise VariationTemperatureAnormale(mesure.id_ruche, variation)


def analyser_mesure(mesure: MesureResponse) -> None:
    """Analyse une mesure en tâche de fond (chute de poids et variation de température)."""
    precedente = mesure_precedente(mesure.id_ruche)
    if precedente is None:
        return

    # 1. Vérification chute de poids
    chute = precedente.poids_kg - mesure.poids_kg
    if chute > SEUIL_CHUTE_KG:
        alerte = Alerte(
            id_ruche=mesure.id_ruche,
            type_alerte="essaimage possible",
            niveau="critique",
            message=f"Chute de poids de {chute:.1f} kg",
            horodatage=datetime.now(timezone.utc),
            traitee=False,
        )
        ALERTES.append(alerte)
        journal.warning(f"ALERTE {alerte.type_alerte} pour la ruche {alerte.id_ruche}")

    # 2. Vérification variation de température (> 10 °C en hausse ou en baisse)
    try:
        verifier_variation_temperature(mesure, precedente)
    except VariationTemperatureAnormale as exc:
        if exc.variation > 0:
            direction = "augmenté"
        else:
            direction = "baissé"
        alerte_temp = Alerte(
            id_ruche=exc.id_ruche,
            type_alerte="temperature",
            niveau="critique",
            message=f"La température a {direction} de {abs(exc.variation):.1f} °C",
            horodatage=datetime.now(timezone.utc),
            traitee=False,
        )
        ALERTES.append(alerte_temp)
        journal.warning(
            f"ALERTE {alerte_temp.type_alerte} pour la ruche {alerte_temp.id_ruche} : {alerte_temp.message}"
        )
