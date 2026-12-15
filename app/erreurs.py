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
    def __init__(self, id_ruche: str, temperature_precedente: float, temperature_actuelle: float):
        self.id_ruche = id_ruche
        self.temperature_precedente = temperature_precedente
        self.temperature_actuelle = temperature_actuelle

class SiteIntrouvable(Exception):
    def __init__(self, id_site: str):
        self.id_site = id_site

#### Gestionnaires
async def gerer_ruche_introuvable(request: Request, exc: RucheIntrouvable):
    ## Message equipe
    journal.warning("Ruche %s introuvable sur %s %s", exc.id_ruche, request.method, request.url.path)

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
        "Variation de température inhabituelle pour la ruche %s: %.1f °C -> %.1f °C",
        exc.id_ruche,
        exc.temperature_precedente,
        exc.temperature_actuelle,
    )

    return JSONResponse(
        status_code=422,
        content={
            "erreur": "variation_temperature",
            "message": (
                f"La température de la ruche {exc.id_ruche} est passée de "
                f"{exc.temperature_precedente:.1f} °C à "
                f"{exc.temperature_actuelle:.1f} °C."
            ),
        },
    )

async def gerer_site_introuvable(request: Request, exc: SiteIntrouvable):
    journal.warning("Site %s introuvable sur %s %s", exc.id_site, request.method, request.url.path)

    return JSONResponse(
        status_code=404,
        content={"erreur": "site_introuvable", "message": f"Le site {exc.id_site} n'existe pas"},
    )