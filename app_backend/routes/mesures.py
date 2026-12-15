from fastapi import APIRouter, BackgroundTasks, Depends, HTTPException, status

from app_backend.analyse import analyser_mesure
from app_backend.dependances import obtenir_mesure, obtenir_ruche_ou_404
from app_backend.donnees import MESURES, derniere_mesure, mesures_ruche, trouver_ruche
from app_backend.erreurs import RucheIntrouvable, TrameRejouee
from app_backend.models import MesureCreate, MesureResponse, RucheCreate

router = APIRouter(tags=["Mesures"])


def verifier_non_rejouee(mesure: MesureCreate) -> None:
    for m in MESURES:
        if m.id_ruche == mesure.id_ruche and m.horodatage == mesure.horodatage:
            raise TrameRejouee(mesure.id_ruche, mesure.horodatage)


@router.get("/mesures", response_model=list[MesureResponse], status_code=status.HTTP_200_OK)
def lister_mesures(id_ruche: str):
    if trouver_ruche(id_ruche) is None:
        raise RucheIntrouvable(id_ruche)
    return mesures_ruche(id_ruche)


@router.get("/ruches/{ruche_id}/mesures", response_model=list[MesureResponse], status_code=status.HTTP_200_OK)
def lister_mesures_ruche(ruche: RucheCreate = Depends(obtenir_ruche_ou_404)):
    return mesures_ruche(ruche.id)


@router.get(
    "/ruches/{ruche_id}/mesures/derniere",
    response_model=MesureResponse,
    status_code=status.HTTP_200_OK,
)
def lire_derniere_mesure(ruche: RucheCreate = Depends(obtenir_ruche_ou_404)):
    mesure = derniere_mesure(ruche.id)
    if mesure is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Aucune mesure trouvée pour la ruche '{ruche.id}'",
        )
    return mesure


@router.post("/mesures", response_model=MesureResponse, status_code=status.HTTP_201_CREATED)
def creer_mesure(mesure: MesureCreate, taches: BackgroundTasks):
    ruche_cible = trouver_ruche(mesure.id_ruche)
    if ruche_cible is None:
        raise RucheIntrouvable(mesure.id_ruche)

    verifier_non_rejouee(mesure)

    nouvel_id = max((m.id for m in MESURES), default=0) + 1
    nouvelle_mesure = MesureResponse(id=nouvel_id, **mesure.model_dump())
    MESURES.append(nouvelle_mesure)
    ruche_cible.poids_kg = mesure.poids_kg
    taches.add_task(analyser_mesure, nouvelle_mesure)
    return nouvelle_mesure


@router.delete("/mesures/{mesure_id}", status_code=status.HTTP_204_NO_CONTENT)
def supprimer_mesure(mesure: MesureResponse = Depends(obtenir_mesure)):
    MESURES.remove(mesure)
