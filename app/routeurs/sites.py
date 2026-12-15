import time
import asyncio
from fastapi import APIRouter, HTTPException, Depends
from app.donnees import SITES, trouver_site
from app.modeles import SiteReponse, SiteCreation
from app.dependances import verifier_admin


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

##on ajout la verification ici verifier_admin
@routeur.post("", status_code=201, response_model=SiteReponse, dependencies=[Depends(verifier_admin)])
def creer_site(fiche: SiteCreation):
    site = SiteCreation(**fiche.model_dump())
    SITES.append(site)
    return site

##on ajout la verification ici verifier_admin
@routeur.delete("/{id_sites}", status_code=204, dependencies=[Depends(verifier_admin)])
def supprimer_sites(id_sites: str):
    site = trouver_site(id_sites)
    if site is None:
        raise HTTPException(status_code=404, detail="Site Introuvable")
    SITES.remove(site)


    ### Passerelle
async def interroger_paralelle(id_site: str):
    await asyncio.sleep(1)
    return {"id_site": id_site, "etat": "en ligne"}



@routeur.get("/{id_sites}/synchronisation/")

async def synchronisation_sites(id_site: str):
        return await interroger_paralelle(id_site)


@routeur.get("/{id_sites}/synchronisation/sequencielle")
async def synchroniser_un_par_un():
    debut= time.perf_counter()
    resultats = []
    for site in SITES:
        resultat = await interroger_paralelle(site.id)
        resultats.append(resultat)
    fin = time.perf_counter()
    duree = fin - debut
    return {"resultats": resultats, "duree": duree}

@routeur.get("/{id_sites}/synchronisation/paralelle")
async def synchroniser_tout():
    debut = time.perf_counter()
    taches = [interroger_paralelle(site.id) for site in SITES]
    resultats = await asyncio.gather(*taches)
    fin = time.perf_counter()
    duree = fin - debut
    return {"resultats": resultats, "duree": duree}