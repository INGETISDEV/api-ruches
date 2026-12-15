from fastapi import APIRouter, status

from app_backend.donnees import ALERTES
from app_backend.models import Alerte

router = APIRouter(prefix="/alertes", tags=["Alertes"])


@router.get("", response_model=list[Alerte], status_code=status.HTTP_200_OK)
def lister_alertes(
    id_ruche: str | None = None,
    type_alerte: str | None = None,
):
    resultat = []
    for alerte in ALERTES:
        if id_ruche is not None and alerte.id_ruche != id_ruche:
            continue
        if type_alerte is not None and alerte.type_alerte != type_alerte:
            continue
        resultat.append(alerte)
    return resultat
