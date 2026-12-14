from fastapi import FastAPI, HTTPException
from app.donnees import RUCHES, SITES

app = FastAPI()

@app.get("/", tags=["EndPoint"])
def sante():
    return {"statut": "API Marche bien"}

@app.get("/ruches", tags=["ruches"])
def lister_ruches(id_site: str | None = None, limite: int = 2):
    resultat = []
    for ruche in RUCHES:
        if id_site is None or ruche["id_site"] == id_site:
            resultat.append(ruche)
    return resultat[:limite]
    #return RUCHES

@app.get("/ruches/{id_ruche}", tags=["ruches"])
def lister_ruche_par_id(id_ruche: str):
    for ruche in RUCHES:
        if ruche["id"] == id_ruche:
            return ruche
    raise HTTPException(status_code=404, detail="Ruche Introuvable")


### SITES
@app.get("/sites", tags=["sites"])
def lister_sites():
    return SITES
