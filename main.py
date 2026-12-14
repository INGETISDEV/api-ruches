from fastapi import FastAPI, HTTPException, Depends, Header
from typing import Optional
from app.donnees import SITES, RUCHES
app = FastAPI()

# ==================== AUTHENTIFICATION SIMULÉE ====================

UTILISATEURS = {
    "token-apiculteur": {"username": "jean", "role": "apiculteur"},
    "token-admin": {"username": "alice", "role": "administrateur"},
}

def get_current_user(x_token: Optional[str] = Header(None)):
    if not x_token or x_token not in UTILISATEURS:
        raise HTTPException(status_code=401, detail="Token manquant ou invalide")
    return UTILISATEURS[x_token]

def require_apiculteur(user: dict = Depends(get_current_user)):
    if user["role"] != "apiculteur":
        raise HTTPException(status_code=403, detail="Action réservée uniquement aux apiculteurs")
    return user

def require_admin(user: dict = Depends(get_current_user)):
    if user["role"] != "administrateur":
        raise HTTPException(status_code=403, detail="Action réservée uniquement aux administrateurs")
    return user

# ================================================================

@app.get("/")
def accueil():
    return {"message": "Bienvenue sur l'API des Ruches"}

@app.get("/sites")
def get_sites():
    return SITES

@app.get("/ruches")
def get_ruches():
    return RUCHES
@app.get("/ruches/{id_ruche}")
def get_ruche(id_ruche: str):
    for ruche in RUCHES:
        if ruche["id"] == id_ruche:
            return ruche
    raise HTTPException(status_code=404, detail=f"Ruche {id_ruche} introuvable")
from pydantic import BaseModel

class RucheCreate(BaseModel):
    id: str
    id_site: str
    cooperative: str
    poids_kg: float

class SiteCreate(BaseModel):
    id: str
    nom: str
    pays: str
    climat: str

# QUESTION 1
@app.post("/ruches", status_code=201)
def creer_ruche(nouvelle_ruche: RucheCreate, user: dict = Depends(require_apiculteur)):
    RUCHES.append(nouvelle_ruche.model_dump())
    return {"message": "Ruche créée", "par": user["username"]}

# QUESTION 2
@app.post("/sites", status_code=201)
def creer_site(nouveau_site: SiteCreate, user: dict = Depends(require_admin)):
    SITES.append(nouveau_site.model_dump())
    return {"message": "Site créé", "par": user["username"]}

# QUESTION 3
@app.delete("/sites/{id_site}")
def supprimer_site(id_site: str, user: dict = Depends(require_admin)):
    for i, site in enumerate(SITES):
        if site["id"] == id_site:
            SITES.pop(i)
            return {"message": f"Site {id_site} supprimé"}
    raise HTTPException(status_code=404, detail="Site introuvable")