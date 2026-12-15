from fastapi import APIRouter

from app.donnees import ALERTES
from app.modeles import Alerte

routeur = APIRouter(prefix="/alertes", tags=["Alertes"])

@routeur.get("", response_model=list[Alerte])
def lister_alertes(id_ruche: str | None = None, type: str | None = None):
    resultat = []
    for alerte in ALERTES:
        id_correspondant = id_ruche is None or alerte.id_ruche == id_ruche
        type_correspondant = type is None or alerte.type == type
        if id_correspondant and type_correspondant:
            resultat.append(alerte)
    return resultat