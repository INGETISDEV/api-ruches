import logging

from fastapi import FastAPI

from app.erreurs import (
    RucheIntrouvable,
    SiteIntrouvable,
    TrameRejouee,
    VariationTemperatureErreur,
    gerer_ruche_introuvable,
    gerer_site_introuvable,
    gerer_trame_rejouee,
    gerer_variation_temperature,
)
from app.routeurs import alertes, mesures, ruches, sites

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s: %(message)s",
)

app = FastAPI()

# === J1 ===
app.include_router(ruches.routeur)
app.include_router(sites.routeur)
app.include_router(mesures.routeur)

# === J2 ===
app.include_router(alertes.routeur)

app.add_exception_handler(RucheIntrouvable, gerer_ruche_introuvable)
app.add_exception_handler(TrameRejouee, gerer_trame_rejouee)
app.add_exception_handler(SiteIntrouvable, gerer_site_introuvable)
app.add_exception_handler(VariationTemperatureErreur, gerer_variation_temperature)


# === J1 ===
@app.get("/", tags=["EndPoint"])
def sante():
    return {"statut": "API Marche bien"}
