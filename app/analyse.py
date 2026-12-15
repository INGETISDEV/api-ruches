from datetime import datetime
import logging

from app.donnees import ALERTES, mesure_precedente
from app.erreurs import ChocThermique
from app.modeles import Alerte, Mesure

journal = logging.getLogger("queenBe")

SEUIL_CHUTE_KG = 5
ECART_THERMIQUE_MAX = 10


def controler_ecart_thermique(mesure_actuelle: Mesure, ancienne_mesure: Mesure):
    ecart_degres = mesure_actuelle.temps_interne_c - ancienne_mesure.temps_interne_c
    if abs(ecart_degres) > ECART_THERMIQUE_MAX:
        raise ChocThermique(mesure_actuelle.id_ruche, ecart_degres)


def analyser_mesure(mesure: Mesure):
    try:
        ancienne = mesure_precedente(mesure)
        if ancienne is None:
            return

        chute = ancienne.poids_kg - mesure.poids_kg
        if chute > SEUIL_CHUTE_KG:
            alerte = Alerte(
                id_ruche=mesure.id_ruche,
                type="essaimage possible",
                message=f"Chute de poids de {chute:.1f} kg",
                creee_le=datetime.now(),
            )
            ALERTES.append(alerte)
            journal.info("Alerte %s créée pour %s", alerte.type, alerte.id_ruche)

        try:
            controler_ecart_thermique(mesure, ancienne)
        except ChocThermique as exc:
            tendance = "augmenté" if exc.ecart_degres > 0 else "baissé"
            alerte_thermique = Alerte(
                id_ruche=mesure.id_ruche,
                type="temperature",
                message=f"Choc thermique détecté : la température a {tendance} de {abs(exc.ecart_degres):.1f} °C",
                creee_le=datetime.now(),
            )
            ALERTES.append(alerte_thermique)
            journal.warning(
                "Alerte %s créée pour %s : %s",
                alerte_thermique.type,
                alerte_thermique.id_ruche,
                alerte_thermique.message,
            )
    except Exception:
        journal.exception("Echec de l'analyse de la mesure %s", mesure.id_ruche)
