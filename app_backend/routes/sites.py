from fastapi import APIRouter, Depends, HTTPException, status

from app_backend.dependances import obtenir_site, verifier_admin
from app_backend.donnees import RUCHES, SITES, trouver_site
from app_backend.models import SiteCreate, SiteResponse

router = APIRouter(prefix="/sites", tags=["Sites"])


@router.get("", response_model=list[SiteResponse], status_code=status.HTTP_200_OK)
def lister_sites():
    return SITES


@router.get("/{site_id}", response_model=SiteResponse, status_code=status.HTTP_200_OK)
def lire_site(site: dict = Depends(obtenir_site)):
    return site


@router.post(
    "",
    response_model=SiteResponse,
    status_code=status.HTTP_201_CREATED,
    dependencies=[Depends(verifier_admin)],
)
def creer_site(site: SiteCreate):
    if trouver_site(site.id) is not None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Le site '{site.id}' existe déjà",
        )
    nouveau_site = site.model_dump()
    SITES.append(nouveau_site)
    return nouveau_site


@router.delete(
    "/{site_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    dependencies=[Depends(verifier_admin)],
)
def supprimer_site(site: dict = Depends(obtenir_site)):
    if any(r["id_site"] == site["id"] for r in RUCHES):
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Impossible de supprimer le site '{site['id']}' : des ruches y sont encore associées",
        )
    SITES.remove(site)
