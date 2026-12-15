from fastapi import APIRouter, Depends  # Depends sert à brancher une dépendance sur une route
from app.donnees import SITES, trouver_site
from app.modeles import SiteReponse, SiteCreation
from app.dependances import verifier_admin  # dépendance qui réserve l'accès à l'administrateur (TP du 14/12)
from app.erreurs import SiteIntrouvable  # QST 4 (15/12) : exception levée quand un site n'existe pas
import asyncio
import time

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

# TP 14/12 - QST 2 : seul l'administrateur peut créer un site
@routeur.post("", status_code=201, response_model=SiteReponse, dependencies=[Depends(verifier_admin)])
def creer_site(fiche: SiteCreation):
    site = SiteCreation(**fiche.model_dump())  # copie les données reçues dans un nouveau site
    SITES.append(site)                         # ajoute le site à la liste
    return site                                # renvoie le site créé

# TP 14/12 - QST 2 : seul l'administrateur peut supprimer un site
@routeur.delete("/{id_sites}", status_code=204, dependencies=[Depends(verifier_admin)])
def supprimer_sites(id_sites: str):
    site = trouver_site(id_sites)              # cherche le site par son id
    if site is None:                           # s'il n'existe pas...
        raise SiteIntrouvable(id_sites)        # ...QST 4 : on lève notre exception (renvoie un 404 propre)
    SITES.remove(site)                         # sinon on le supprime

### Passerelle

async def interroger_passerelle(id_site: str):
    await asyncio.sleep(1)
    return {"id_site": id_site, "etat": "en ligne" }

@routeur.get("/{id_site}/synchronisation")
async def synchroniser_sites(id_site: str):
    if trouver_site(id_site) is None:          # QST 4 : on refuse de synchroniser un site qui n'existe pas
        raise SiteIntrouvable(id_site)         # ...404 "site_introuvable"
    return await interroger_passerelle(id_site)

@routeur.get("/synchronisation/sequentielle")
async def synchroniser_un_par_un():
    debut = time.perf_counter()
    resultats = []
    for id_site in SITES:
        resultat = await interroger_passerelle(id_site)
        resultats.append(resultat)
    fin = round(time.perf_counter()-debut, 1)
    return {"duree_s": fin, "sites": resultats}

@routeur.get("/synchronisation/parallele")
async def synchroniser_tous():
    debut = time.perf_counter()
    taches = []
    for id_site in SITES:
        taches.append(interroger_passerelle(id_site))
    resultats = await asyncio.gather(*taches)
    fin = round(time.perf_counter()-debut, 1)
    return {"duree_s": fin, "sites": resultats}
