from datetime import datetime, timezone

from app_backend.donnees import ALERTES, mesure_precedente
from app_backend.models import Alerte

SEUIL_CHUTE_KG = 5.0


def analyser_mesure(mesure: dict) -> None:
    """Analyse une nouvelle mesure en arrière-plan et crée une alerte si chute de poids > 5 kg."""
    precedente = mesure_precedente(mesure["id_ruche"])
    if precedente is None:
        return

    chute = precedente["poids_kg"] - mesure["poids_kg"]
    if chute > SEUIL_CHUTE_KG:
        alerte = Alerte(
            id_ruche=mesure["id_ruche"],
            type_alerte="essaimage possible",
            niveau="critique",
            message=f"Chute de poids de {chute:.1f} kg",
            horodatage=datetime.now(timezone.utc),
            traitee=False,
        )
        ALERTES.append(alerte.model_dump(mode="json"))
        print(f"NOTIFICATION ALERTE {alerte.type_alerte} POUR LA RUCHE {alerte.id_ruche}")
