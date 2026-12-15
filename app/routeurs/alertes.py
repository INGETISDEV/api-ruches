from fastapi import APIRouter
from app.donnees import ALERTES
from app.modeles import Alerte

routeur = APIRouter(prefix = "/alertes", tags = ["Alertes"])

@routeur.get("", response_model = list[Alerte])
def lister_alertes(id_ruche: str | None = None):
    resultat = []
    for alerte in ALERTES:
        if id_ruche is None or alerte.id_ruche == id_ruche:
            resultat.append(alerte)
    return resultat

@routeur.get("/{id_ruche}/temperature")
def temperature(id_ruche: str | None):
    resultat = []
    for alerte in ALERTES:
        if id_ruche is None or alerte.id_ruche == id_ruche:
            resultat.append(alerte)
    return resultat



