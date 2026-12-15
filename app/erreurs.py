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


