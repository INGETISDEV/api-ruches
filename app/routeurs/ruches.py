from __future__ import annotations

from fastapi import APIRouter, Depends

from app.dependances import obtenir_ruche_ou_404, verifier_admin, verifier_apiculteur
from app.donnees import RUCHES
from app.modeles import RucheCreation, RucheReponse

routeur = APIRouter(prefix="/ruches", tags=["Ruches"])


# === J1 ===
@routeur.get("")
def lister_ruches(id_site: str | None = None, limite: int = len(RUCHES)):
    resultat = []
    for ruche in RUCHES:
        if id_site is None or ruche.id_site == id_site:
            resultat.append(ruche)
    return resultat[:limite]


@routeur.get("/statistiques")
def statistiques_ruches():
    nombre = len(RUCHES)
    if nombre == 0:
        return {"nombres_ruches": 0, "poids_kg": 0}
    total = 0
    for ruche in RUCHES:
        total = total + ruche.poids_kg
    return {"nombres_ruches": nombre, "poids_kg": round(total / nombre, 1)}


@routeur.get("/{id_ruche}", response_model=RucheReponse)
def lister_ruche_par_id(ruche: RucheCreation = Depends(obtenir_ruche_ou_404)):
    return ruche


@routeur.post(
    "",
    status_code=201,
    response_model=RucheReponse,
    dependencies=[Depends(verifier_apiculteur)],
)
def creer_ruche(fiche: RucheCreation):
    ruche = RucheCreation(**fiche.model_dump())
    RUCHES.append(ruche)
    return ruche


@routeur.delete(
    "/{id_ruche}", status_code=204, dependencies=[Depends(verifier_admin)]
)
def supprimer_ruches(ruche: RucheCreation = Depends(obtenir_ruche_ou_404)):
    RUCHES.remove(ruche)
