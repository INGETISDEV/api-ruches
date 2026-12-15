from fastapi import APIRouter, HTTPException, Depends
from app.donnees import SITES, trouver_site
from app.modeles import SiteReponse, SiteCreation
from app.dependances import verifier_admin
import asyncio
import time
from app.erreurs import SiteIntrouvable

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

@routeur.post("", status_code=201, response_model=SiteReponse, dependencies=[Depends(verifier_admin)])
def creer_site(fiche: SiteCreation):
    site = SiteCreation(**fiche.model_dump())
    SITES.append(site)
    return site

@routeur.delete("/{id_sites}", status_code=204, dependencies=[Depends(verifier_admin)])
def supprimer_sites(id_sites: str):
    site = trouver_site(id_sites)
    if site is None:
        raise SiteIntrouvable(id_sites)
    SITES.remove(site)

### Passerelle
async def interroger_passerelle(id_site):
    await asyncio.sleep(1) # faire une pause de 1s sans bloque l'api
    return {"id_site": id_site, "etat": "en ligne" }

@routeur.get("/{id_site}/synchronisation")
async def synchroniser_sites(id_site: str):
    return await interroger_passerelle(id_site)

@routeur.get("/{id_ruche}/synchronisation/sequentielle")

async def synchroniser_un_par_un():
    debut = time.perf_counter() # compter la performance
    resultats = []
    for id_site in SITES:
        resultat = await interroger_passerelle(id_site)
        resultats.append(resultat)

    fin = round(time.perf_counter()- debut, 1)
    return {"duree_s": fin, "sites": resultats}

@routeur.get("/{id_site}/synchronisation/parallele")
async def synchroniser_tous():
    debut = time.perf_counter()
    taches = []
    for id_site in SITES:
        taches.append(interroger_passerelle(id_site))
    resultats = await asyncio.gather(*taches)
    fin = round(time.perf_counter() - debut, 1)
    return {"duree_s": fin, "sites": resultats}