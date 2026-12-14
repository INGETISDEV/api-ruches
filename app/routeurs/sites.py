from __future__ import annotations

from fastapi import APIRouter, Depends
from app.donnees import SITES
from app.modeles import SiteReponse, SiteCreation
from app.dependances import verifier_admin, obtenir_site_ou_404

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


@routeur.delete("/{id_site}", status_code=204, dependencies=[Depends(verifier_admin)])
def supprimer_sites(site: SiteCreation = Depends(obtenir_site_ou_404)):
    SITES.remove(site)
