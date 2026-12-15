from fastapi import APIRouter, BackgroundTasks

from app.analyse import analyser_mesure
from app.dependances import obtenir_ruche_ou_404
from app.donnees import MESURES
from app.erreurs import TrameRejouee
from app.modeles import Mesure

routeur = APIRouter(prefix="/mesures", tags=["Mesures"])


# === J2 ===
def verifier_non_rejouee(mesure: Mesure):
    for m in MESURES:
        if m.id_ruche == mesure.id_ruche and m.horodatage == mesure.horodatage:
            raise TrameRejouee(mesure.id_ruche, mesure.horodatage)


# === J1 ===
@routeur.post("", status_code=201, response_model=Mesure)
def recevoir_mesure(mesure: Mesure, taches: BackgroundTasks):
    obtenir_ruche_ou_404(mesure.id_ruche)
    verifier_non_rejouee(mesure)
    MESURES.append(mesure)
    # === J2 ===
    taches.add_task(analyser_mesure, mesure)
    return mesure


# === J1 ===
@routeur.get("/ruches/{id_ruche}/mesures")
def lister_mesure_ruches(id_ruche: str):
    obtenir_ruche_ou_404(id_ruche)
    res = []
    for mesure in MESURES:
        if mesure.id_ruche == id_ruche:
            res.append(mesure)
    return res
