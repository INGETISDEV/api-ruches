import logging

from fastapi import Request
from fastapi.responses import JSONResponse

journal = logging.getLogger("queenBe")

class RucheIntrouvable(Exception):
    def __init__(self, id_ruche:str):
        self.id_ruche = id_ruche

class SiteIntrouvable(Exception):
    def __init__(self, id_site:str):
        self.id_site = id_site

class TrameRejouee(Exception):
    def __init__(self, id_ruche: str, horodatage):
        self.id_ruche = id_ruche
        self.horodatage = horodatage

class Temperature(Exception):
    def __init__(self, id_ruche, temps_interne_c):
        self.id_ruche = id_ruche
        self.temps_interne_c = temps_interne_c

#### Gestionnaires
async def gerer_ruche_introuvable(request: Request, exc: RucheIntrouvable):
    ## Message equipe
    journal.warning(f"Ruche {exc.id_ruche} introuvable"f"sur {request.method} {request.url.path}")

    #Message pour le client
    return JSONResponse(
        status_code=404,
        content={"erreur":"ruche_introuvable", "message":f"La ruche {exc.id_ruche} n'existe pas"},
    )

async def gerer_site_introuvable(request: Request, exc: SiteIntrouvable):
    ## Message equipe
    journal.warning(f"Site {exc.id_site} introuvable"f"sur {request.method} {request.url.path}")

    #Message pour le client
    return JSONResponse(
        status_code=404,
        content={"erreur":"site_introuvable", "message":f"Le site {exc.id_site} n'existe pas"},
    )


async def gerer_trame_rejouee(request: Request, exc: TrameRejouee):
    journal.warning("Trame rejouée refusée: %s %s", exc.id_ruche, exc.horodatage)

    return JSONResponse(
        status_code=409,
        content={"erreur": "trame_rejouee", "message": "Cette mesure a déjà été reçue."},
    )

async def gerer_temperature_ruche(request: Request, exc: Temperature):
    if exc.temps_interne_c < 10 :
        journal.warning("Température ruche %s est en baisse %s ", exc.id_ruche, exc.temps_interne_c)
        return JSONResponse(
                status_code= 409,
                content={"erreur": "temperature", "message": "temperature en baisse"},
            )

    elif exc.temps_interne_c > 10 :
        journal.warning("Température ruche: %s %s ", exc.id_ruche, exc.temps_interne_c)

        return JSONResponse(
                status_code= 409,
                content={"erreur": "temperature", "message": "temperature en hausse"},
            )