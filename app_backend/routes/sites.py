import asyncio
import time

from fastapi import APIRouter, Depends, HTTPException, status

from app_backend.dependances import obtenir_site_ou_404, verifier_admin
from app_backend.donnees import RUCHES, SITES, trouver_site
from app_backend.models import SiteCreate, SiteResponse

router = APIRouter(prefix="/sites", tags=["Sites"])


async def interroger_passerelle(ruche: dict) -> dict:
    """Simule un appel réseau asynchrone vers le capteur d'une ruche via la passerelle."""
    delai = 1.0
    await asyncio.sleep(delai)
    return {
        "id_ruche": ruche["id"],
        "cooperative": ruche["cooperative"],
        "statut": ruche["statut"],
        "poids_kg": ruche["poids_kg"],
        "statut_passerelle": "en_ligne",
        "latence_s": delai,
    }


@router.get("", response_model=list[SiteResponse], status_code=status.HTTP_200_OK)
def lister_sites():
    return SITES


@router.get("/{site_id}/passerelle/sequentiel", status_code=status.HTTP_200_OK)
async def verifier_passerelle_sequentiel(site: dict = Depends(obtenir_site_ou_404)):
    ruches_site = [r for r in RUCHES if r["id_site"] == site["id"]]
    debut = time.perf_counter()
    resultats = []
    for ruche in ruches_site:
        resultats.append(await interroger_passerelle(ruche))
    duree_fin = round(time.perf_counter() - debut, 2)
    return {
        "site": site["id"],
        "nom": site["nom"],
        "mode": "sequentiel",
        "duree_totale_s": duree_fin,
        "ruches": resultats,
    }


@router.get("/{site_id}/passerelle/parallele", status_code=status.HTTP_200_OK)
async def verifier_passerelle_parallele(site: dict = Depends(obtenir_site_ou_404)):
    ruches_site = [r for r in RUCHES if r["id_site"] == site["id"]]
    debut = time.perf_counter()
    resultats = await asyncio.gather(*(interroger_passerelle(ruche) for ruche in ruches_site))
    duree_fin = round(time.perf_counter() - debut, 2)
    return {
        "site": site["id"],
        "nom": site["nom"],
        "mode": "parallele",
        "duree_totale_s": duree_fin,
        "ruches": list(resultats),
    }


@router.get("/{site_id}", response_model=SiteResponse, status_code=status.HTTP_200_OK)
def lire_site(site: dict = Depends(obtenir_site_ou_404)):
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
def supprimer_site(site: dict = Depends(obtenir_site_ou_404)):
    if any(r["id_site"] == site["id"] for r in RUCHES):
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Impossible de supprimer le site '{site['id']}' : des ruches y sont encore associées",
        )
    SITES.remove(site)
