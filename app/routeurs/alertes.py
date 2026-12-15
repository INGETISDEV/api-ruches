from fastapi import APIRouter

from app.donnees import ALERTES
from app.modeles import Alerte

routeur = APIRouter(prefix="/alertes", tags=["Alertes"])

@routeur.get("", response_model=list[Alerte])
def lister_alertes(
    id_ruche: str | None = None,
    type: str | None = None,
    type_alerte: str | None = None,
    temperature: bool | None = None,
):
    resultat = []
    filtre_type = type_alerte or type
    for alerte in ALERTES:
        if id_ruche is None or alerte.id_ruche == id_ruche:
            if filtre_type is not None and filtre_type.lower() not in alerte.type.lower():
                continue
            if temperature is True and "temperature" not in alerte.type.lower():
                continue
            resultat.append(alerte)
    return resultat