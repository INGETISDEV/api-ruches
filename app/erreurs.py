import logging

from fastapi import Request
from fastapi.responses import JSONResponse

journal = logging.getLogger("queenBe")


class RucheIntrouvable(Exception):
    def __init__(self, id_ruche: str):
        self.id_ruche = id_ruche


class TrameRejouee(Exception):
    def __init__(self, id_ruche: str, horodatage):
        self.id_ruche = id_ruche
        self.horodatage = horodatage


class ErreurTemperature(Exception):
    def __init__(self, id_ruche: str, variation: float):
        self.id_ruche = id_ruche
        self.variation = variation


class SiteIntrouvable(Exception):
    def __init__(self, id_site: str):
        self.id_site = id_site


### Gestionnaires
async def gerer_ruche_introuvable(request: Request, exc: RucheIntrouvable):
    journal.warning(
        "Ruche %s introuvable sur %s %s",
        exc.id_ruche, request.method, request.url.path
    )
    return JSONResponse(
        status_code=404,
        content={
            "erreur": "ruche_introuvable",
            "message": f"La ruche {exc.id_ruche} n'existe pas",
        },
    )


async def gerer_trame_rejouee(request: Request, exc: TrameRejouee):
    journal.warning("Trame rejouée refusée: %s %s", exc.id_ruche, exc.horodatage)
    return JSONResponse(
        status_code=409,
        content={"erreur": "trame_rejouee", "message": "Cette mesure a déjà été reçue."},
    )


async def gerer_erreur_temperature(request: Request, exc: ErreurTemperature):
    journal.warning(
        "Variation de température excessive pour %s : %s °C",
        exc.id_ruche, exc.variation
    )
    return JSONResponse(
        status_code=422,
        content={
            "erreur": "temperature_anormale",
            "message": (
                f"Ruche {exc.id_ruche} : variation de température "
                f"de {exc.variation:+.1f} °C (> 10 °C)"
            ),
        },
    )


async def gerer_site_introuvable(request: Request, exc: SiteIntrouvable):
    journal.warning(
        "Site %s introuvable sur %s %s",
        exc.id_site, request.method, request.url.path
    )
    return JSONResponse(
        status_code=404,
        content={
            "erreur": "site_introuvable",
            "message": f"Le site {exc.id_site} n'existe pas",
        },
    )