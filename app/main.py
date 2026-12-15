import logging

from fastapi import FastAPI
from app.routeurs import ruches, sites, mesures, alertes
from app.erreurs import RucheIntrouvable, TrameRejouee, gerer_ruche_introuvable, gerer_trame_rejouee
from app.erreurs import SiteIntrouvable, ErreurTemperature, gerer_site_introuvable, gerer_erreur_temperature  # QST 3 et 4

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
app.add_exception_handler(TrameRejouee, gerer_trame_rejouee)
app.add_exception_handler(SiteIntrouvable, gerer_site_introuvable)      # QST 4 : 404 "site_introuvable"
app.add_exception_handler(ErreurTemperature, gerer_erreur_temperature)  # QST 3 : filet de sécurité

@app.get("/", tags=["EndPoint"])
def sante():
    return {"statut": "API Marche bien"}