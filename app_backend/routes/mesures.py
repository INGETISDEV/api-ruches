from fastapi import APIRouter, BackgroundTasks, Depends, HTTPException, status

from app_backend.analyse import analyser_mesure
from app_backend.dependances import obtenir_mesure, obtenir_ruche_ou_404
from app_backend.donnees import MESURES, trouver_ruche
from app_backend.erreurs import RucheIntrouvable, TrameRejouee
from app_backend.models import MesureCreate, MesureResponse

router = APIRouter(tags=["Mesures"])

def verifier_non_rejouee(donnees_mesure: dict) -> None:
    for m in MESURES:
        if (
            m["id_ruche"] == donnees_mesure["id_ruche"]
            and m["horodatage"] == donnees_mesure["horodatage"]
        ):
            raise TrameRejouee(donnees_mesure["id_ruche"], donnees_mesure["horodatage"])
        
     

@router.get("/mesures", response_model=list[MesureResponse], status_code=status.HTTP_200_OK)
def lister_mesures(id_ruche: str):
    if trouver_ruche(id_ruche) is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Ruche '{id_ruche}' introuvable",
        )
    return [m for m in MESURES if m["id_ruche"] == id_ruche]


@router.get("/ruches/{ruche_id}/mesures", response_model=list[MesureResponse], status_code=status.HTTP_200_OK)
def lister_mesures_ruche(ruche: dict = Depends(obtenir_ruche_ou_404)):
    return [m for m in MESURES if m["id_ruche"] == ruche["id"]]


@router.get(
    "/ruches/{ruche_id}/mesures/derniere",
    response_model=MesureResponse,
    status_code=status.HTTP_200_OK,
)
def lire_derniere_mesure(ruche: dict = Depends(obtenir_ruche_ou_404)):
    mesures_ruche = [m for m in MESURES if m["id_ruche"] == ruche["id"]]
    if not mesures_ruche:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Aucune mesure trouvée pour la ruche '{ruche['id']}'",
        )
    return max(mesures_ruche, key=lambda m: m["horodatage"])


@router.post("/mesures", response_model=MesureResponse, status_code=status.HTTP_201_CREATED)
def creer_mesure(mesure: MesureCreate, taches: BackgroundTasks):
    ruche_cible = trouver_ruche(mesure.id_ruche)
    if ruche_cible is None:
        raise RucheIntrouvable(mesure.id_ruche)

    donnees_mesure = mesure.model_dump(mode="json")
    verifier_non_rejouee(donnees_mesure)

    nouvel_id = max((m["id"] for m in MESURES), default=0) + 1
    nouvelle_mesure = {"id": nouvel_id, **donnees_mesure}
    MESURES.append(nouvelle_mesure)
    ruche_cible["poids_kg"] = mesure.poids_kg
    taches.add_task(analyser_mesure, nouvelle_mesure)
    return nouvelle_mesure


@router.delete("/mesures/{mesure_id}", status_code=status.HTTP_204_NO_CONTENT)
def supprimer_mesure(mesure: dict = Depends(obtenir_mesure)):
    MESURES.remove(mesure)
