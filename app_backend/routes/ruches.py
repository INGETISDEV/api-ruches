from fastapi import APIRouter, Depends, HTTPException, status

from app_backend.dependances import obtenir_ruche_ou_404, verifier_apiculteur
from app_backend.donnees import RUCHES, trouver_ruche, trouver_site
from app_backend.models import RucheCreate, RucheResponse, RucheUpdate

router = APIRouter(prefix="/ruches", tags=["Ruches"])


@router.get("", response_model=list[RucheResponse], status_code=status.HTTP_200_OK)
def lister_ruches(id_site: str | None = None):
    if id_site is not None:
        return [ruche for ruche in RUCHES if ruche["id_site"] == id_site]
    return RUCHES


@router.get("/stats", status_code=status.HTTP_200_OK)
def stat_ruches():
    nombre = len(RUCHES)
    if nombre == 0:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Aucune ruche disponible pour calculer les statistiques",
        )

    total = 0.0
    for r in RUCHES:
        total += r["poids_kg"]

    poids = [r["poids_kg"] for r in RUCHES]
    return {
        "nombre_ruches": nombre,
        "poids_total_kg": round(total, 2),
        "poids_moyen_kg": round(total / nombre, 2),
        "poids_min_kg": min(poids),
        "poids_max_kg": max(poids),
    }


@router.get("/{ruche_id}", response_model=RucheResponse, status_code=status.HTTP_200_OK)
def lire_ruche(ruche: dict = Depends(obtenir_ruche_ou_404)):
    return ruche


@router.post(
    "",
    response_model=RucheResponse,
    status_code=status.HTTP_201_CREATED,
    dependencies=[Depends(verifier_apiculteur)],
)
def creer_ruche(ruche: RucheCreate):
    if trouver_ruche(ruche.id) is not None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"La ruche '{ruche.id}' existe déjà",
        )
    if trouver_site(ruche.id_site) is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Site '{ruche.id_site}' introuvable",
        )
    nouvelle_ruche = ruche.model_dump()
    RUCHES.append(nouvelle_ruche)
    return nouvelle_ruche


@router.put("/{ruche_id}", response_model=RucheResponse, status_code=status.HTTP_200_OK)
def update_ruche(ruche_update: RucheUpdate, ruche: dict = Depends(obtenir_ruche_ou_404)):
    champs = ruche_update.model_dump(exclude_unset=True, exclude_none=True)
    if "id_site" in champs and trouver_site(champs["id_site"]) is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Site '{champs['id_site']}' introuvable",
        )
    ruche.update(champs)
    return ruche


@router.delete(
    "/{ruche_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    dependencies=[Depends(verifier_apiculteur)],
)
def supprimer_ruche(ruche: dict = Depends(obtenir_ruche_ou_404)):
    RUCHES.remove(ruche)
