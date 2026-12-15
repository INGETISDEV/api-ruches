from fastapi import FastAPI
from app.routeurs import ruches, sites, mesures, alertes

app = FastAPI()

app.include_router(ruches.routeur)
app.include_router(sites.routeur)
app.include_router(mesures.routeur)
app.include_router(alertes.routeur)

@app.get("/", tags=["EndPoint"])
def sante():
    return {"statut": "API Marche bien"}