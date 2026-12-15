from __future__ import annotations

from fastapi import APIRouter, Query

from app.donnees import ALERTES, ERREURS_TEMPERATURE
from app.modeles import Alerte

routeur = APIRouter(prefix="/alertes", tags=["Alertes"])


# === J2 ===
@routeur.get("", response_model=list[Alerte])
def lister_alertes(
    id_ruche: str | None = None,
    type: str | None = Query(default=None),
    uniquement_temperature: bool = Query(default=False),
):
    filtre_type = "temperature" if uniquement_temperature else type
    resultat = []
    for alerte in ALERTES:
        if id_ruche is not None and alerte.id_ruche != id_ruche:
            continue
        if filtre_type is not None and alerte.type != filtre_type:
            continue
        resultat.append(alerte)
    return resultat


@routeur.get("/erreurs-temperature")
def lister_erreurs_temperature():
    return ERREURS_TEMPERATURE
