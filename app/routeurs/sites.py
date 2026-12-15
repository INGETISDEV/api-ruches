#from fastapi import APIRouter, HTTPException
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

#@routeur.post("", status_code=201, response_model=SiteReponse)
@routeur.post("", status_code=201, response_model=SiteReponse, dependencies=[Depends(verifier_admin)])
def creer_site(fiche: SiteCreation):
    site = SiteCreation(**fiche.model_dump())
    SITES.append(site)
    return site

#@routeur.delete("/{id_sites}", status_code=204)
@routeur.delete("/{id_sites}", status_code=204, dependencies=[Depends(verifier_admin)])
def supprimer_sites(id_sites: str):
    site = trouver_site(id_sites)
    if site is None:
        raise HTTPException(status_code=404, detail="Site Introuvable")
    SITES.remove(site)