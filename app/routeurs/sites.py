
from fastapi import APIRouter, HTTPException, Depends
from app.donnees import SITES, trouver_site
from app.modeles import SiteReponse, SiteCreation
from app.dependances import verifier_admin

routeur = APIRouter(prefix="/sites", tags=["Sites"])


@routeur.get("")
def lister_sites(nom: str | None = None):
    if nom:
        resultat = []
        for site in SITES:
            if nom.lower() in site.nom.lower():
                resultat.append(site)
        return resultat
    return SITES


# QUESTION 2 : SEUL L'ADMINISTRATEUR PEUT CREER UN SITE

@routeur.post(
    "",
    status_code=201,
    response_model=SiteReponse,
    dependencies=[Depends(verifier_admin)]
)
def creer_site(fiche: SiteCreation):
    site = SiteCreation(**fiche.model_dump())
    SITES.append(site)
    return site


# QUESTION 3 : SEUL L'ADMINISTRATEUR PEUT SUPPRIMER UN SITE

@routeur.delete(
    "/{id_sites}",
    status_code=204,
    dependencies=[Depends(verifier_admin)]
)
def supprimer_sites(id_sites: str):
    site = trouver_site(id_sites)

    if site is None:
        raise HTTPException(
            status_code=404,
            detail="Site Introuvable"
        )

    SITES.remove(site)
