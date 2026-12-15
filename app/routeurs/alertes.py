from fastapi import APIRouter

from app.donnees import ALERTES
from app.modeles import Alerte

routeur = APIRouter(prefix="/alertes", tags=["Alertes"])

# QST 5 : le paramètre "type" permet de n'afficher que les alertes de température
# exemple : GET /alertes?type=temperature
@routeur.get("", response_model=list[Alerte])
def lister_alertes(id_ruche: str | None = None, type: str | None = None):
    resultat = []
    for alerte in ALERTES:
        bonne_ruche = id_ruche is None or alerte.id_ruche == id_ruche  # filtre par ruche (code du prof)
        bon_type = type is None or alerte.type == type                 # QST 5 : filtre par type d'alerte
        if bonne_ruche and bon_type:                                   # on garde l'alerte si les deux filtres passent
            resultat.append(alerte)
    return resultat
