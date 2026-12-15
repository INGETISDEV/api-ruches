from fastapi import FastAPI, HTTPException, Depends, Header
from typing import Optional
from pydantic import BaseModel
from app.donnees import SITES, RUCHES

app = FastAPI()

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

@app.get("/ruches")
def get_ruches():
    return RUCHES

@app.post("/ruches", status_code=201)
def creer_ruche(nouvelle_ruche: RucheCreate, user: dict = Depends(require_apiculteur)):
    RUCHES.append(nouvelle_ruche.model_dump())
    return {"message": "Ruche créée", "par": user["username"]}

@app.post("/sites", status_code=201)
def creer_site(nouveau_site: SiteCreate, user: dict = Depends(require_admin)):
    SITES.append(nouveau_site.model_dump())
    return {"message": "Site créé", "par": user["username"]}