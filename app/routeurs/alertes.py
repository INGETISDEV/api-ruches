from fastapi import APIRouter, Query

from app.donnees import ALERTES
from app.modeles import Alerte, TYPE_ALERTE_TEMPERATURE_QUEENBEE

routeur = APIRouter(prefix="/alertes", tags=["Alertes"])

@routeur.get("", response_model=list[Alerte])
def lister_alertes(
    id_ruche: str | None = None,
    type_alerte_queenbee: str | None = Query(default=None, alias="type"),
):
    resultat = []
    for alerte in ALERTES:
        if (
            (id_ruche is None or alerte.id_ruche == id_ruche)
            and (
                type_alerte_queenbee is None
                or alerte.type == type_alerte_queenbee
            )
        ):
            resultat.append(alerte)
    return resultat