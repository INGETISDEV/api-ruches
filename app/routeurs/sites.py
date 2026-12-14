from fastapi import APIRouter, Depends, Header
from app.dependances import ( admin_add_site, admin_del_site, obtenir_site_ou_404, )
from fastapi import APIRouter, HTTPException
from app.donnees import SITES, trouver_site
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

# @routeur.post("", status_code=201, response_model=SiteReponse)
# def creer_site(fiche: SiteCreation):
#     site = SiteCreation(**fiche.model_dump())
#     SITES.append(site)
#     return site


# @routeur.delete("/{id_sites}", status_code=204)
# def supprimer_sites(id_sites: str):
#     site = trouver_site(id_sites)
#     if site is None:
#         raise HTTPException(status_code=404, detail="Site Introuvable")
#     SITES.remove(site)
    
    

@routeur.post("", status_code=201, response_model=SiteReponse)
def creer_site(
    fiche: SiteCreation,
    x_role: str = Header(""),
):
    return admin_add_site(x_role, fiche)


@routeur.delete("/{id_site}", status_code=204)
def supprimer_site(
    site: SiteCreation = Depends(obtenir_site_ou_404),
    x_role: str = Header(""),
):
    admin_del_site(x_role, site)