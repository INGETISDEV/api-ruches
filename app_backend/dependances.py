from fastapi import Depends, HTTPException, status
from fastapi.security import APIKeyHeader

from app_backend.donnees import trouver_mesure, trouver_ruche, trouver_site
from app_backend.erreurs import RucheIntrouvable, SiteIntrouvable
from app_backend.models import MesureResponse, RucheCreate, SiteCreate

api_key_header = APIKeyHeader(name="X-API-Key", auto_error=False)

CLES_API = {
    "cle-admin-secret": "admin",
    "cle-apiculteur-secret": "apiculteur",
}


def obtenir_role(api_key: str | None = Depends(api_key_header)) -> str:
    if api_key is None or api_key not in CLES_API:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Clé API manquante ou invalide (header X-API-Key)",
        )
    return CLES_API[api_key]


def verifier_admin(role: str = Depends(obtenir_role)) -> str:
    if role != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Accès refusé : réservé au rôle 'admin'",
        )
    return role


def verifier_apiculteur(role: str = Depends(obtenir_role)) -> str:
    if role != "apiculteur":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Accès refusé : réservé au rôle 'apiculteur'",
        )
    return role


def obtenir_site_ou_404(site_id: str) -> SiteCreate:
    site = trouver_site(site_id)
    if site is None:
        raise SiteIntrouvable(site_id)
    return site


def obtenir_ruche_ou_404(ruche_id: str) -> RucheCreate:
    ruche = trouver_ruche(ruche_id)
    if ruche is None:
        raise RucheIntrouvable(ruche_id)
    return ruche


obtenir_site = obtenir_site_ou_404
obtenir_ruche = obtenir_ruche_ou_404


def obtenir_mesure(mesure_id: int) -> MesureResponse:
    mesure = trouver_mesure(mesure_id)
    if mesure is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Mesure '{mesure_id}' introuvable",
        )
    return mesure
