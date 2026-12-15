import logging

from fastapi import Request
from fastapi.responses import JSONResponse

journal = logging.getLogger("queenBe")

class RucheIntrouvable(Exception):
    def __init__(self, id_ruche:str):
        self.id_ruche = id_ruche

class TrameRejouee(Exception):
    def __init__(self, id_ruche: str, horodatage):
        self.id_ruche = id_ruche
        self.horodatage = horodatage

class VariationTemperature(Exception):
    def __init__(self, id_ruche: str, difference_c: float):
        self.id_ruche = id_ruche
        self.difference_c = difference_c

class SiteIntrouvable(Exception):
    def __init__(self, id_site: str):
        self.id_site = id_site

ErreurTemperature = VariationTemperature

#### Gestionnaires
async def gerer_ruche_introuvable(request: Request, exc: RucheIntrouvable):
    ## Message equipe
    journal.warning(f"Ruche {exc.id_ruche} introubale"f"sur {request.method} {request.url.path}")

    #Message pour le client
    return JSONResponse(
        status_code=404,
        content={"erreur":"ruche_introuvable", "message":f"La ruche {exc.id_ruche} n'existe pas"},
    )

async def gerer_trame_rejouee(request: Request, exc: TrameRejouee):
    journal.warning("Trame rejouée refusée: %s %s", exc.id_ruche, exc.horodatage)

    return JSONResponse(
        status_code=409,
        content={"erreur": "trame_rejouee", "message": "Cette mesure a déjà été reçue."},
    )

async def gerer_variation_temperature(request: Request, exc: VariationTemperature):
    journal.warning(
        "Variation de température importante: %s %.1f °C",
        exc.id_ruche,
        exc.difference_c,
    )
    return JSONResponse(
        status_code=422,
        content={
            "erreur": "variation_temperature",
            "message": f"La température varie de {abs(exc.difference_c):.1f} °C.",
        },
    )

async def gerer_site_introuvable(request: Request, exc: SiteIntrouvable):
    journal.warning("Site %s introuvable sur %s", exc.id_site, request.url.path)
    return JSONResponse(
        status_code=404,
        content={
            "erreur": "site_introuvable",
            "message": f"Le site {exc.id_site} n'existe pas",
        },
    )