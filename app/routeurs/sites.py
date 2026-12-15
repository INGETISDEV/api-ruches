import asyncio
import time
from fastapi import APIRouter, Depends

from app.dependances import obtenir_site_ou_404, verifier_admin
from app.donnees import SITES
from app.modeles import SiteReponse, SiteCreation

routeur = APIRouter(prefix="/sites", tags=["Sites"])


### SITES
@routeur.get("")
def lister_sites(nom: str | None = None):
    if nom:
        resultat = []
        for site in SITES:
            if nom.lower() in site.nom.lower():
                resultat.append(site)
        return resultat
    return SITES


@routeur.get("/synchronisation/sequentielle")
async def synchroniser_un_par_un():
    debut = time.perf_counter()
    resultats = []
    for site in SITES:
        resultat = await interroger_passerelle(site.id)
        resultats.append(resultat)
    fin = round(time.perf_counter() - debut, 1)
    return {"duree_s": fin, "sites": resultats}


@routeur.get("/synchronisation/parallele")
async def synchroniser_tous():
    debut = time.perf_counter()
    taches = []
    for site in SITES:
        taches.append(interroger_passerelle(site.id))
    resultats = await asyncio.gather(*taches)
    fin = round(time.perf_counter() - debut, 1)
    return {"duree_s": fin, "sites": resultats}


@routeur.get("/{id_site}", response_model=SiteReponse)
def lire_site(site: SiteCreation = Depends(obtenir_site_ou_404)):
    return site


@routeur.post("", status_code=201, response_model=SiteReponse, dependencies=[Depends(verifier_admin)])
def creer_site(fiche: SiteCreation):
    site = SiteCreation(**fiche.model_dump())
    SITES.append(site)
    return site


@routeur.delete("/{id_site}", status_code=204, dependencies=[Depends(verifier_admin)])
def supprimer_sites(site: SiteCreation = Depends(obtenir_site_ou_404)):
    SITES.remove(site)


### Passerelle
async def interroger_passerelle(id_site: str):
    await asyncio.sleep(1)
    return {"id_site": id_site, "etat": "en ligne"}


@routeur.get("/{id_site}/synchronisation")
async def synchroniser_sites(site: SiteCreation = Depends(obtenir_site_ou_404)):
    return await interroger_passerelle(site.id)
