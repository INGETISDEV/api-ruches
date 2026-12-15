from fastapi import APIRouter

from app.donnees import ALERTES
from app.modeles import Alerte

routeur = APIRouter(prefix="/alertes", tags=["Alertes"])

@routeur.get("", response_model=list[Alerte])
def lister_alertes_ruche(id_ruche: str | None = None, traitee: bool | None = None):
    resultat = []
    for alerte in ALERTES:
        if id_ruche is not None and alerte.id_ruche != id_ruche:
            continue
        if traitee is not None and alerte.traitee != traitee:
            continue
        resultat.append(alerte)
    return resultat


@routeur.get("/temperature", response_model=list[Alerte])
def lister_alertes_temperature():
    return [z for z in ALERTES if "température" == z.type and not z.traitee]