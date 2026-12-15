import logging

from fastapi import Request
from fastapi.responses import JSONResponse

journal = logging.getLogger("queenBe")


class RucheIntrouvable(Exception):
    def __init__(self, id_ruche: str):
        self.id_ruche = id_ruche


class SiteInconnu(Exception):
    def __init__(self, code_site: str):
        self.code_site = code_site


class TrameRejouee(Exception):
    def __init__(self, id_ruche: str, horodatage):
        self.id_ruche = id_ruche
        self.horodatage = horodatage


class ChocThermique(Exception):
    def __init__(self, id_ruche: str, ecart_degres: float):
        self.id_ruche = id_ruche
        self.ecart_degres = ecart_degres


#### Gestionnaires
async def gerer_ruche_introuvable(request: Request, exc: RucheIntrouvable):
    journal.warning(f"Ruche {exc.id_ruche} introuvable sur {request.method} {request.url.path}")
    return JSONResponse(
        status_code=404,
        content={"erreur": "ruche_introuvable", "message": f"La ruche {exc.id_ruche} n'existe pas"},
    )


async def gerer_site_inconnu(request: Request, exc: SiteInconnu):
    journal.warning(f"Site {exc.code_site} inconnu sur {request.method} {request.url.path}")
    return JSONResponse(
        status_code=404,
        content={"erreur": "site_inconnu", "message": f"Aucun site trouvé avec le code {exc.code_site}"},
    )


async def gerer_trame_rejouee(request: Request, exc: TrameRejouee):
    journal.warning("Trame rejouée refusée: %s %s", exc.id_ruche, exc.horodatage)
    return JSONResponse(
        status_code=409,
        content={"erreur": "trame_rejouee", "message": "Cette mesure a déjà été reçue."},
    )


async def gerer_choc_thermique(request: Request, exc: ChocThermique):
    tendance = "augmenté" if exc.ecart_degres > 0 else "baissé"
    details = (
        f"Choc thermique détecté sur la ruche {exc.id_ruche} : "
        f"la température a {tendance} de {abs(exc.ecart_degres):.1f} °C"
    )
    journal.warning("Choc thermique: %s", details)
    return JSONResponse(
        status_code=400,
        content={"erreur": "choc_thermique", "message": details},
    )
