from fastapi import APIRouter

from app.donnees import ALERTES
from app.modeles import Alerte

routeur = APIRouter(prefix="/alertes", tags=["Alertes"])

@routeur.get("", response_model=list[Alerte])
def lister_alertes(id_ruche: str | None = None, type_alerte: str | None = None):
    resultat = []
    for alerte in ALERTES:
        bonne_ruche = id_ruche is None or alerte.id_ruche == id_ruche
        bon_type = type_alerte is None or alerte.type == type_alerte
        if bonne_ruche and bon_type:
            resultat.append(alerte)
    return resultat