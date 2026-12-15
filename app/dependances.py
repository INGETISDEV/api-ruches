from fastapi import Header, HTTPException

from app.donnees import trouver_ruche, trouver_site
from app.erreurs import RucheIntrouvable, SiteIntrouvable
from app.modeles import RucheCreation, SiteCreation


# === J1 ===
def obtenir_ruche_ou_404(id_ruche: str) -> RucheCreation:
    ruche = trouver_ruche(id_ruche)
    if ruche is None:
        raise RucheIntrouvable(id_ruche)
    return ruche


# === J2 ===
def obtenir_site_ou_404(id_site: str) -> SiteCreation:
    site = trouver_site(id_site)
    if site is None:
        raise SiteIntrouvable(id_site)
    return site


# === J1 ===
def verifier_admin(x_role: str = Header("")):
    if x_role != "admin":
        raise HTTPException(status_code=403, detail="Réservé à l'administrateur")


def verifier_apiculteur(x_role: str = Header("")):
    if x_role != "apiculteur":
        raise HTTPException(status_code=403, detail="Réservé à l'apiculteur")
