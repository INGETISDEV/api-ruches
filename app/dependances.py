from fastapi import HTTPException, Header
from app.modeles import RucheCreation, SiteCreation
from app.donnees import  trouver_ruche, trouver_site
from app.erreurs import RucheIntrouvable, SiteIntrouvable  # QST 4 : on importe la nouvelle exception

def obtenir_ruche_ou_404(id_ruche: str) -> RucheCreation:
    ruche = trouver_ruche(id_ruche)
    if ruche is None:
        raise RucheIntrouvable(id_ruche)
    return ruche

def obtenir_site_ou_404(id_site: str) -> SiteCreation:
    site = trouver_site(id_site)
    if site is None:
        raise SiteIntrouvable(id_site)  # QST 4 : exception personnalisée au lieu d'une HTTPException
    return site

def verifier_admin(x_role: str = Header("")):  # lit l'en-tête HTTP "X-Role"
    if x_role != "admin":  # si ce n'est pas l'admin...
        raise HTTPException(status_code=403, detail="Réservé à l'administrateur")  # ...403

def verifier_apiculteur(x_role: str = Header("")):  # lit l'en-tête HTTP "X-Role"
    if x_role != "apiculteur":  # si ce n'est pas l'apiculteur...
        raise HTTPException(status_code=403, detail="Réservé à l'apiculteur")  # ...403