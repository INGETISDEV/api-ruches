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
    
    
def apiculteur_creer_ruche(x_role, ruche: RucheCreation):
    if x_role != "apiculteur":
        raise HTTPException(status_code=403, detail="Réservé à l'apiculteur")
    RUCHES.append(ruche)
    return ruche


def admin_add_site(x_role: str, site: SiteCreation) -> SiteCreation:
    if x_role != "admin":
        raise HTTPException(status_code=403, detail="Réservé à l'administrateur")
    SITES.append(site)
    return site


def admin_del_site(
    x_role: str,
    site: SiteCreation,
) -> None:
    if x_role != "admin":
        raise HTTPException(
            status_code=403,
            detail="Réservé à l'administrateur",
        )

    SITES.remove(site)
