import logging
from decimal import Decimal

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

class SiteIntrouvable(Exception):
    def __init__(self, id_site: str):
        self.id_site = id_site
        super().__init__(f"Le site {id_site} n'existe pas")


class VariationTemperature(Exception):
    def __init__(self, variation: Decimal):
        self.variation = variation
        direction = "augmenté" if variation > 0 else "baissé"
        amplitude = format(abs(variation).normalize(), "f").replace(".", ",")
        super().__init__(f"La température a {direction} de {amplitude} °C")


#### Gestionnaires
async def gerer_site_introuvable(request: Request, exc: SiteIntrouvable):
    journal.warning("Site %s introuvable sur %s %s", exc.id_site, request.method, request.url.path)
    return JSONResponse(
        status_code=404,
        content={"erreur": "site_introuvable", "message": str(exc)},
    )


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