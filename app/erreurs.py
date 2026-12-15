import logging

from fastapi import Request
from fastapi.responses import JSONResponse

# === J2 ===
journal = logging.getLogger("queenBe")


class RucheIntrouvable(Exception):
    def __init__(self, id_ruche: str):
        self.id_ruche = id_ruche


class TrameRejouee(Exception):
    def __init__(self, id_ruche: str, horodatage):
        self.id_ruche = id_ruche
        self.horodatage = horodatage


class SiteIntrouvable(Exception):
    def __init__(self, id_site: str):
        self.id_site = id_site


class VariationTemperatureErreur(Exception):
    def __init__(self, id_ruche: str, variation_c: float, message: str):
        self.id_ruche = id_ruche
        self.variation_c = variation_c
        self.message = message
        super().__init__(message)


async def gerer_ruche_introuvable(request: Request, exc: RucheIntrouvable):
    journal.warning(f"Ruche {exc.id_ruche} introuvable sur {request.method} {request.url.path}")
    return JSONResponse(
        status_code=404,
        content={"erreur": "ruche_introuvable", "message": f"La ruche {exc.id_ruche} n'existe pas"},
    )


async def gerer_trame_rejouee(request: Request, exc: TrameRejouee):
    journal.warning("Trame rejouée refusée: %s %s", exc.id_ruche, exc.horodatage)
    return JSONResponse(
        status_code=409,
        content={"erreur": "trame_rejouee", "message": "Cette mesure a déjà été reçue."},
    )


async def gerer_site_introuvable(request: Request, exc: SiteIntrouvable):
    journal.warning(f"Site {exc.id_site} introuvable sur {request.method} {request.url.path}")
    return JSONResponse(
        status_code=404,
        content={"erreur": "site_introuvable", "message": f"Le site {exc.id_site} n'existe pas"},
    )


async def gerer_variation_temperature(request: Request, exc: VariationTemperatureErreur):
    journal.error("Erreur variation température ruche %s: %s", exc.id_ruche, exc.message)
    return JSONResponse(
        status_code=422,
        content={
            "erreur": "variation_temperature",
            "id_ruche": exc.id_ruche,
            "variation_c": exc.variation_c,
            "message": exc.message,
        },
    )
