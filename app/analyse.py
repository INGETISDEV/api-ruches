from datetime import datetime
import logging

from app.donnees import ALERTES, mesure_precedente
from app.modeles import Alerte, Mesure
from app.erreurs import ErreurTemperature  # QST 3 : notre exception de température

journal = logging.getLogger("queenBe")

SEUIL_CHUTE_KG = 5
SEUIL_VARIATION_TEMP_C = 10            # QST 1 : au-delà de 10 °C de variation, c'est une erreur
TYPE_ALERTE_TEMPERATURE = "temperature"  # QST 5 : type utilisé pour filtrer les alertes de température


# QST 1 : vérifie la variation de température entre deux mesures et lève une erreur si elle dépasse le seuil
def verifier_variation_temperature(precedente: Mesure, mesure: Mesure):
    ecart = mesure.temps_interne_c - precedente.temps_interne_c  # positif = hausse, négatif = baisse
    if abs(ecart) > SEUIL_VARIATION_TEMP_C:                       # abs() : on compte la hausse ET la baisse
        raise ErreurTemperature(mesure.id_ruche, precedente.temps_interne_c, mesure.temps_interne_c)  # QST 3


# QST 2 : construit l'alerte de température à partir de l'erreur
def creer_alerte_temperature(erreur: ErreurTemperature) -> Alerte:
    sens = "augmenté" if erreur.ecart_c > 0 else "baissé"  # le message dit si ça monte ou si ça descend
    message = (
        f"La température de la ruche {erreur.id_ruche} a {sens} de {abs(erreur.ecart_c):.1f} °C "
        f"(de {erreur.ancienne_c:.1f} °C à {erreur.nouvelle_c:.1f} °C)"
    )  # ex. : "La température de la ruche SN-CASA-014 a augmenté de 12.0 °C (de 34.0 °C à 46.0 °C)"
    return Alerte(
        id_ruche=erreur.id_ruche,
        type=TYPE_ALERTE_TEMPERATURE,  # permet le filtre /alertes?type=temperature
        message=message,
        creee_le=datetime.now(),
    )


# Appelée en tâche de fond (BackgroundTasks) après chaque mesure reçue
def analyser_mesure(mesure: Mesure):
    try:
        precedente = mesure_precedente(mesure)
        if precedente is None:
            return

        # Analyse du poids (code du prof)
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

        # QST 1 à 3 : analyse de la température
        try:
            verifier_variation_temperature(precedente, mesure)  # lève ErreurTemperature si > 10 °C
        except ErreurTemperature as erreur:                     # QST 3 : on gère l'erreur ici...
            journal.warning("Erreur de température : %s", erreur)  # ...on la trace pour l'équipe
            ALERTES.append(creer_alerte_temperature(erreur))     # ...et on crée l'alerte (QST 2)
    except Exception:
        journal.exception("Echec de l'analyse de la mesure %s", mesure.id_ruche)
