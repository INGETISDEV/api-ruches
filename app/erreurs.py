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

#### QST 3 (15/12) : erreur de température
class ErreurTemperature(Exception):
    # Levée quand la température d'une ruche varie de plus du seuil entre deux mesures
    def __init__(self, id_ruche: str, ancienne_c: float, nouvelle_c: float):
        self.id_ruche = id_ruche                  # ruche concernée
        self.ancienne_c = ancienne_c              # température de la mesure précédente
        self.nouvelle_c = nouvelle_c              # température de la nouvelle mesure
        self.ecart_c = nouvelle_c - ancienne_c    # écart signé : positif = hausse, négatif = baisse
        super().__init__(f"Variation de température de {self.ecart_c:+.1f} °C sur {id_ruche}")  # message lisible dans les logs

#### QST 4 (15/12) : site introuvable
class SiteIntrouvable(Exception):
    # Levée quand on demande un site qui n'existe pas
    def __init__(self, id_site: str):
        self.id_site = id_site  # on garde l'id pour le message d'erreur

async def gerer_site_introuvable(request: Request, exc: SiteIntrouvable):
    # Message pour l'équipe (dans les logs du serveur)
    journal.warning("Site %s introuvable sur %s %s", exc.id_site, request.method, request.url.path)
    # Message pour le client (réponse JSON propre, comme pour les ruches)
    return JSONResponse(
        status_code=404,
        content={"erreur": "site_introuvable", "message": f"Le site {exc.id_site} n'existe pas"},
    )

async def gerer_erreur_temperature(request: Request, exc: ErreurTemperature):
    # Filet de sécurité si l'erreur remonte jusqu'à une route (normalement elle est gérée dans l'analyse)
    journal.error("Erreur de température non gérée : %s", exc)
    return JSONResponse(
        status_code=422,
        content={"erreur": "erreur_temperature", "message": str(exc), "ecart_c": round(exc.ecart_c, 1)},
    )
