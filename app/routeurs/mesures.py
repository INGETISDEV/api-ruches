from fastapi import APIRouter, HTTPException, BackgroundTasks
from app.donnees import MESURES, trouver_ruche
from app.modeles import Mesure
from app.analyse import analyser_mesure, analyser_temperature
from app.erreurs import RucheIntrouvable, TrameRejouee

routeur = APIRouter(prefix="/mesures", tags=["Mesures"])

def verifier_non_rejouee(mesure: Mesure):
    for m in MESURES:
        if m.id_ruche == mesure.id_ruche and m.horodatage == mesure.horodatage:
            raise TrameRejouee(mesure.id_ruche, mesure.horodatage)

@routeur.post("", status_code=201, response_model=Mesure)

def recevoir_mesure(mesure: Mesure, taches: BackgroundTasks):
    if trouver_ruche(mesure.id_ruche) is None:
        raise RucheIntrouvable(mesure.id_ruche)
    verifier_non_rejouee(mesure)
    MESURES.append(mesure)
    taches.add_task(analyser_mesure, mesure)
    return mesure

@routeur.post("/{id_ruche}/temperature", status_code=201, response_model=Mesure)
def recevoir_mesure(mesure: Mesure, taches: BackgroundTasks):
    if trouver_ruche(mesure.id_ruche) is None:
        raise RucheIntrouvable(mesure.id_ruche)
    MESURES.append(mesure)
    taches.add_task(analyser_temperature, mesure)
    return mesure

@routeur.get("/ruches/{id_ruche}/mesures")
def lister_mesure_ruches(id_ruche: str):
    if trouver_ruche(id_ruche) is None:
        raise RucheIntrouvable(id_ruche)
    res = []
    for mesure in MESURES:
        if mesure.id_ruche == id_ruche:
            res.append(mesure)
    return res