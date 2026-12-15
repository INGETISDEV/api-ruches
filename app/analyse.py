from datetime import datetime

from app.donnees import ALERTES, mesure_precedente
from app.modeles import Alerte, Mesure

SEUIL_CHUTE_KG = 5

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
        print(f"NOTIFICATION ALERTE {alerte.type} POUR LA RUCHE {alerte.id_ruche}")
    