import logging

from fastapi import FastAPI
from app.routeurs import ruches, sites, mesures, alertes
from app.erreurs import (
    RucheIntrouvable,
    SiteQueenBeeIntrouvable,
    TrameRejouee,
    gerer_ruche_introuvable,
    gerer_site_queenbee_introuvable,
    gerer_trame_rejouee,
)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s: %(message)s"
)

app = FastAPI()

app.include_router(ruches.routeur)
app.include_router(sites.routeur)
app.include_router(mesures.routeur)
app.include_router(alertes.routeur)

## Erreurs
app.add_exception_handler(RucheIntrouvable, gerer_ruche_introuvable)
app.add_exception_handler(SiteQueenBeeIntrouvable, gerer_site_queenbee_introuvable)
app.add_exception_handler(TrameRejouee, gerer_trame_rejouee)

@app.get("/", tags=["EndPoint"])
def sante():
    return {"statut": "API Marche bien"}