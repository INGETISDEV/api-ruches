from fastapi import APIRouter

from app.donnees import ALERTES
from app.modeles import Alerte

routeur = APIRouter(prefix="/alertes", tags=["Alertes"])

@routeur.get("", response_model=list[Alerte])
def lister_alertes(id_ruche: str | None = None, type: str | None = None):
    resultat = []
    for alerte in ALERTES:
        if id_ruche is not None and alerte.id_ruche != id_ruche:
            continue
        if type is not None and alerte.type != type:
            continue
        resultat.append(alerte)
    return resultat
