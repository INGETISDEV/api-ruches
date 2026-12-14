from fastapi import FastAPI
from app.routeurs import ruches, sites, mesures

app = FastAPI()

app.include_router(ruches.routeur)
app.include_router(sites.routeur)
app.include_router(mesures.routeur)

@app.get("/", tags=["EndPoint"])
def sante():
    return {"statut": "API Marche bien"}