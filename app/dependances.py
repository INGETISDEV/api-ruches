from fastapi import HTTPException, Header
from app.modeles import RucheCreation, SiteCreation
from app.donnees import RUCHES, trouver_ruche, SITES, trouver_site



def obtenir_ruche_ou_404(id_ruche: str) -> RucheCreation:
    ruche = trouver_ruche(id_ruche)
    if ruche is None:
        raise HTTPException(status_code=404, detail="Ruche Introuvable")
    return ruche

def obtenir_site_ou_404(id_site: str) -> SiteCreation:
    site = trouver_site(id_site)
    if site is None:
        raise HTTPException(status_code=404, detail="Site Introuvable")
    return site

def verifier_admin(x_role: str = Header("")):
    if x_role != "admin":
        raise HTTPException(status_code=403, detail="Réservé à l'administrateur")
    
def verifier_apiculteur(x_role: str = Header("")):
    if x_role != "apiculteur":
        raise HTTPException(status_code=403, detail="Réservé aux apiculteurs")
    

def verifier_admin_site(x_role: str = Header("")):
    if x_role != "admin":
        raise HTTPException(status_code=403, detail="Réservé à l'administrateur pour créer et supprimer un site")
