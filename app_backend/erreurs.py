import logging

from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse

journal = logging.getLogger("queenbe")
journal.setLevel(logging.INFO)

if not journal.handlers:
    formateur = logging.Formatter("[%(asctime)s] %(levelname)s - %(message)s")

    handler_console = logging.StreamHandler()
    handler_console.setFormatter(formateur)

    handler_fichier = logging.FileHandler("api_ruches.log", encoding="utf-8")
    handler_fichier.setFormatter(formateur)

    journal.addHandler(handler_console)
    journal.addHandler(handler_fichier)


class RucheIntrouvable(Exception):
    def __init__(self, id_ruche: str):
        self.id_ruche = id_ruche


class SiteIntrouvable(Exception):
    def __init__(self, id_site: str):
        self.id_site = id_site


class VariationTemperatureAnormale(Exception):
    def __init__(self, id_ruche: str, variation: float):
        self.id_ruche = id_ruche
        self.variation = variation


class TrameRejouee(Exception):
    def __init__(self, id_ruche: str, horodatage):
        self.id_ruche = id_ruche
        self.horodatage = horodatage


### Gestionnaires
async def gerer_ruche_introuvable(request: Request, exc: RucheIntrouvable):
    journal.warning(
        f"Ruche '{exc.id_ruche}' introuvable sur {request.method} {request.url.path}"
    )
    return JSONResponse(
        status_code=status.HTTP_404_NOT_FOUND,
        content={
            "erreur": "Ruche introuvable",
            "message": f"La ruche '{exc.id_ruche}' n'existe pas",
        },
    )


async def gerer_site_introuvable(request: Request, exc: SiteIntrouvable):
    journal.warning(
        f"Site '{exc.id_site}' introuvable sur {request.method} {request.url.path}"
    )
    return JSONResponse(
        status_code=status.HTTP_404_NOT_FOUND,
        content={
            "erreur": "Site introuvable",
            "message": f"Le site '{exc.id_site}' n'existe pas",
        },
    )


async def gerer_trame_rejouee(request: Request, exc: TrameRejouee):
    journal.warning(
        f"Trame rejouée pour la ruche '{exc.id_ruche}' ({exc.horodatage}) "
        f"sur {request.method} {request.url.path}"
    )
    return JSONResponse(
        status_code=status.HTTP_409_CONFLICT,
        content={
            "erreur": "Trame rejouée",
            "message": (
                f"Une mesure pour la ruche '{exc.id_ruche}' à {exc.horodatage} "
                f"a déjà été enregistrée"
            ),
        },
    )


async def gerer_variation_temperature(request: Request, exc: VariationTemperatureAnormale):
    if exc.variation > 0:
        direction = "augmenté"
    else:
        direction = "baissé"
    message = (
        f"La température de la ruche '{exc.id_ruche}' a {direction} "
        f"de {abs(exc.variation):.1f} °C"
    )
    journal.warning(f"Erreur température : {message} sur {request.method} {request.url.path}")
    return JSONResponse(
        status_code=status.HTTP_400_BAD_REQUEST,
        content={
            "erreur": "variation_temperature",
            "message": message,
        },
    )


def enregistrer_gestionnaires_erreurs(app: FastAPI) -> None:
    app.add_exception_handler(RucheIntrouvable, gerer_ruche_introuvable)
    app.add_exception_handler(SiteIntrouvable, gerer_site_introuvable)
    app.add_exception_handler(TrameRejouee, gerer_trame_rejouee)
    app.add_exception_handler(VariationTemperatureAnormale, gerer_variation_temperature)
