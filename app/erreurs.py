import logging

from fastapi import Request
from fastapi.responses import JSONResponse

journal = logging.getLogger("queenBe")

class RucheIntrouvable(Exception):
    def __init__(self, id_ruche:str):
        self.id_ruche = id_ruche

class SiteQueenBeeIntrouvable(Exception):
    def __init__(self, identifiant_site_queenbee: str):
        self.identifiant_site_queenbee = identifiant_site_queenbee
        super().__init__(f"Le site {identifiant_site_queenbee} n'existe pas")

class TrameRejouee(Exception):
    def __init__(self, id_ruche: str, horodatage):
        self.id_ruche = id_ruche
        self.horodatage = horodatage

class VariationThermiqueQueenBeeExcessive(Exception):
    def __init__(
        self,
        identifiant_ruche: str,
        temperature_avant_c: float,
        temperature_apres_c: float,
    ):
        self.identifiant_ruche = identifiant_ruche
        self.variation_temperature_c = temperature_apres_c - temperature_avant_c
        super().__init__(
            f"Variation de température de {self.variation_temperature_c:+.1f} °C "
            f"pour {identifiant_ruche}"
        )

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

async def gerer_site_queenbee_introuvable(
    requete_queenbee: Request,
    erreur_site_queenbee: SiteQueenBeeIntrouvable,
):
    journal.warning(
        "Site %s introuvable sur %s %s",
        erreur_site_queenbee.identifiant_site_queenbee,
        requete_queenbee.method,
        requete_queenbee.url.path,
    )
    return JSONResponse(
        status_code=404,
        content={
            "erreur": "site_introuvable",
            "message": (
                f"Le site {erreur_site_queenbee.identifiant_site_queenbee} "
                "n'existe pas"
            ),
        },
    )