import logging
from fastapi import FastAPI
from app.routeurs import ruches, sites, mesures, alertes
from app.erreurs import (
    gerer_ruche_introuvable,
    RucheIntrouvableException,
    TrameRejouee,
    gerer_trame_rejouee,
    SiteIntrouvableException,
    gerer_site_introuvable,
    ErreurTemperatureException,
    gerer_erreur_temperature,
)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)

app = FastAPI()

app.include_router(ruches.routeur)
app.include_router(sites.routeur)
app.include_router(mesures.routeur)
app.include_router(alertes.routeur)
app.exception_handler(RucheIntrouvableException)(gerer_ruche_introuvable)
app.exception_handler(TrameRejouee)(gerer_trame_rejouee)
app.exception_handler(SiteIntrouvableException)(gerer_site_introuvable)
app.exception_handler(ErreurTemperatureException)(gerer_erreur_temperature)

@app.get("/", tags=["EndPoint"])
def sante():
    return {"statut": "API Marche bien"}