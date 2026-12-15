from datetime import datetime
import logging

from app.donnees import ALERTES, mesure_precedente
from app.modeles import Alerte, Mesure
from app.erreurs import VariationTemperature

journal = logging.getLogger("queenBe")

SEUIL_CHUTE_KG = 5
SEUIL_VARIATION_TEMP_C = 10

def analyser_mesure(mesure: Mesure):
    try:
        precedente = mesure_precedente(mesure)
        if precedente is None:
            return
        
        variation = mesure.temps_interne_c - precedente.temps_interne_c
        if abs(variation) > SEUIL_VARIATION_TEMP_C:
                sens = "augmenté" if variation > 0 else "baissé"
                alerte = Alerte(
                    id_ruche=mesure.id_ruche,
                    type="temperature",
                    message=f"La température a {sens} de {abs(variation):.1f} °C",
                    creee_le=datetime.now(),
                )
                ALERTES.append(alerte)
                journal.warning("Alerte %s créée pour %s", alerte.type, alerte.id_ruche)
                raise VariationTemperature(mesure.id_ruche, variation)
            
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

    