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

class SiteIntrouvable(Exception):
    def __init__(self, id_site: str):
        self.id_site = id_site

class VariationTemperatureAnormale(Exception):
    # Levée quand la température d'une ruche varie de plus du seuil entre deux mesures.
    def __init__(self, id_ruche: str, ecart_c: float):
        self.id_ruche = id_ruche
        self.ecart_c = ecart_c  # > 0 : hausse, < 0 : baisse

    @property
    def sens(self) -> str:
        return "augmenté" if self.ecart_c > 0 else "baissé"

    def __str__(self):
        return f"Température de la ruche {self.id_ruche} : {self.sens} de {abs(self.ecart_c):.1f} °C"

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

async def gerer_site_introuvable(request: Request, exc: SiteIntrouvable):
    journal.warning("Site %s introuvable sur %s %s", exc.id_site, request.method, request.url.path)

    return JSONResponse(
        status_code=404,
        content={"erreur": "site_introuvable", "message": f"Le site {exc.id_site} n'existe pas"},
    )
