import logging
from fastapi import FastAPI
from app.routeurs import ruches, sites, mesures, alertes
from app.erreurs import gerer_ruche_introuvable,RucheIntrouvableException, TrameRejouee, gerer_trame_rejouee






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


@app.get("/", tags=["EndPoint"])
def sante():
    return {"statut": "API Marche bien"}