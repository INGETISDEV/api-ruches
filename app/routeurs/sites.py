from fastapi import APIRouter, HTTPException, Depends  # Depends sert à brancher une dépendance sur une route
from app.donnees import SITES, trouver_site
from app.modeles import SiteReponse, SiteCreation
from app.dependances import verifier_admin  # dépendance qui réserve l'accès à l'administrateur

routeur = APIRouter(prefix="/sites", tags=["Sites"])  # toutes les routes de ce fichier commencent par /sites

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

# QST 2 : seul l'administrateur peut créer un site
@routeur.post("", status_code=201, response_model=SiteReponse, dependencies=[Depends(verifier_admin)])
def creer_site(fiche: SiteCreation):
    site = SiteCreation(**fiche.model_dump())  # copie les données reçues dans un nouveau site
    SITES.append(site)                         # ajoute le site à la liste
    return site                                # renvoie le site créé

# QST 2 : seul l'administrateur peut supprimer un site
@routeur.delete("/{id_sites}", status_code=204, dependencies=[Depends(verifier_admin)])
def supprimer_sites(id_sites: str):
    site = trouver_site(id_sites)              # cherche le site par son id
    if site is None:                           # s'il n'existe pas...
        raise HTTPException(status_code=404, detail="Site Introuvable")  # ...erreur 404
    SITES.remove(site)                         # sinon on le supprime