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

@app.get("/ruches/statistiques", tags=["ruches"])
def statistiques_ruches():
    nombre = len(RUCHES)
    if nombre == 0:
        return {"nombres_ruches": 0, "poids_kg": 0 }
    total = 0
    for ruche in RUCHES:
        total = total + ruche["poids_kg"]
    return {"nombres_ruches":nombre , "poids_kg": round(total/nombre, 1)}

@app.get("/ruches/{id_ruche}", tags=["ruches"])
def lister_ruche_par_id(id_ruche: str):
    for ruche in RUCHES:
        if ruche["id"] == id_ruche:
            return ruche
    raise HTTPException(status_code=404, detail="Ruche Introuvable")

@app.post("/ruches", status_code=201, tags=["ruches"])
def creer_ruche(ruche: dict):
    RUCHES.append(ruche)
    return ruche

@app.delete("/ruches/{id_ruche}", status_code=204, tags=["ruches"])
def supprimer_ruches(id_ruche: str):
    for ruche in RUCHES:
        if ruche["id"] == id_ruche:
            RUCHES.remove(ruche)
            return
    raise HTTPException(status_code=404, detail="Ruche Introuvable")

### SITES
@app.get("/sites", tags=["sites"])
def lister_sites():
    return SITES
