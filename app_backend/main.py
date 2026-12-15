from fastapi import FastAPI, status

from app_backend.erreurs import (
    RucheIntrouvable,
    SiteIntrouvable,
    TrameRejouee,
    VariationTemperatureAnormale,
    gerer_ruche_introuvable,
    gerer_site_introuvable,
    gerer_trame_rejouee,
    gerer_variation_temperature,
)
from app_backend.routes import alertes_router, mesures_router, ruches_router, sites_router

app = FastAPI(
    title="API Ruches",
    description="API de suivi des sites et des ruches",
    version="0.1.0",
)

app.add_exception_handler(RucheIntrouvable, gerer_ruche_introuvable)
app.add_exception_handler(SiteIntrouvable, gerer_site_introuvable)
app.add_exception_handler(TrameRejouee, gerer_trame_rejouee)
app.add_exception_handler(VariationTemperatureAnormale, gerer_variation_temperature)

app.include_router(sites_router)
app.include_router(ruches_router)
app.include_router(mesures_router)
app.include_router(alertes_router)


@app.get("/", tags=["Système"], status_code=status.HTTP_200_OK)
def lire_racine():
    return {"message": "Bienvenue sur l'API Ruches"}


@app.get("/health", tags=["Système"], status_code=status.HTTP_200_OK)
def sante():
    return {"status": "Healthy"}
