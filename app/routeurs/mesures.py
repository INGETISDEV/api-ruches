from fastapi import APIRouter, HTTPException, BackgroundTasks
from app.donnees import MESURES, trouver_ruche
from app.modeles import Mesure
from app.analyse import analyser_mesure

routeur = APIRouter(prefix="/mesures", tags=["Mesures"])

@routeur.post("", status_code=201)
def recevoir_mesure(mesure: Mesure, taches: BackgroundTasks):
    if trouver_ruche(mesure.id_ruche) is None:
        raise HTTPException(status_code=404, detail="Rouche Introuvable")
    MESURES.append(mesure)
    taches.add_task(analyser_mesure, mesure)
    return mesure

@routeur.get("/ruches/{id_ruche}/mesures")
def lister_mesure_ruches(id_ruche: str):
    if trouver_ruche(id_ruche) is None:
        raise HTTPException(status_code=404, detail="Ruche Introuvable")
    res = []
    for mesure in MESURES:
        if mesure.id_ruche == id_ruche:
            res.append(mesure)
    return res
