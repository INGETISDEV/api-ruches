import logging
from fastapi import Request 
from fastapi.responses import JSONResponse

journal = logging.getLogger("queenbe")


class RucheIntrouvableException(Exception):
    def __init__(self, id_ruche: str):
        self.id_ruche=id_ruche



class TrameRejouee(Exception):
    def __init__(self, id_ruche: str, horodatage):
        self.id_ruche=id_ruche
        self.horodatage=horodatage


#### Gestionnaire

async def gerer_ruche_introuvable(request:Request, exc: RucheIntrouvableException):
    ### Message pour equipe
    journal.warning(f"ruche : {exc.id_ruche} introuvable sur {request.url.path}")
    
    ### Message purclient
    return JSONResponse(
        status_code=404, 
        content={"erreur": "Ruche_introuvable","message": f"la ruche {exc.id_ruche} n'a pas été trouvée"}
    )


async def gerer_trame_rejouee(request:Request, exc: TrameRejouee):
    ### Message pour equipe
    journal.warning(f"trame rejouee : {exc.id_ruche} {exc.horodatage} sur {request.url.path}")
    
    ### Message purclient
    return JSONResponse(
        status_code=409, 
        content={"erreur": "Trame_rejouee","message": f"la trame {exc.id_ruche} {exc.horodatage} a été rejouee"}
    )









### erreur pour site introuvable 


class SiteIntrouvableException(Exception):
    def __init__(self, id_site: str):
        self.id_site=id_site

async def gerer_site_introuvable(request:Request, exc: SiteIntrouvableException):
    journal.warning(f"site : {exc.id_site} introuvable sur {request.url.path}")
    return JSONResponse(
        status_code=404, 
        content={"erreur": "Site_introuvable","message": f"le site {exc.id_site} n'a pas été trouvé"}
    )


### erreur pour variation de température

class ErreurTemperatureException(Exception):
    def __init__(self, id_ruche: str, temp: float):
        self.id_ruche = id_ruche
        self.temp = temp

async def gerer_erreur_temperature(request: Request, exc: ErreurTemperatureException):
    sens = "augmenté" if exc.temp > 0 else "baissé"
    journal.warning(f"température anormale : ruche {exc.id_ruche} ({sens} de {abs(exc.temp):.1f} °C) sur {request.url.path}")
    return JSONResponse(
        status_code=422,
        content={
            "erreur": "Erreur_temperature",
            "message": f"la température de la ruche {exc.id_ruche} a {sens} de {abs(exc.temp):.1f} °C"
        }
    )

