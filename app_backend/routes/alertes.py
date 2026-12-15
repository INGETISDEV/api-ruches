from fastapi import APIRouter, status

from app_backend.donnees import ALERTES
from app_backend.models import Alerte

router = APIRouter(prefix="/alertes", tags=["Alertes"])


@router.get("", response_model=list[Alerte], status_code=status.HTTP_200_OK)
def lister_alertes(id_ruche: str | None = None):
    if id_ruche is not None:
        return [alerte for alerte in ALERTES if alerte["id_ruche"] == id_ruche]
    return ALERTES
