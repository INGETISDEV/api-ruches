from fastapi import APIRouter, HTTPException, Depends  # Depends sert à brancher une dépendance sur une route
from app.modeles import RucheReponse, RucheCreation
from app.donnees import RUCHES, trouver_ruche
from app.dependances import verifier_admin, verifier_apiculteur, obtenir_ruche_ou_404  # on importe la nouvelle dépendance

routeur = APIRouter(prefix="/ruches", tags=["Ruches"])  # toutes les routes de ce fichier commencent par /ruches

@routeur.get("")
def lister_ruches(id_site: str | None = None, limite: int = len(RUCHES)):
    resultat = []
    for ruche in RUCHES:
        if id_site is None or ruche.id_site == id_site:
            resultat.append(ruche)
    return resultat[:limite]

@routeur.get("/statistiques")
def statistiques_ruches():
    nombre = len(RUCHES)
    if nombre == 0:
        return {"nombres_ruches": 0, "poids_kg": 0 }
    total = 0
    for ruche in RUCHES:
        total = total + ruche.poids_kg
    return {"nombres_ruches":nombre , "poids_kg": round(total/nombre, 1)}

@routeur.get("/{id_ruche}", response_model=RucheReponse)
def lister_ruche_par_id(ruche: RucheCreation = Depends(obtenir_ruche_ou_404) ):
    return ruche

# QST 1 : seul l'apiculteur peut créer une ruche (dépendance vérifiée avant la fonction)
@routeur.post("", status_code=201, response_model=RucheReponse, dependencies=[Depends(verifier_apiculteur)])
def creer_ruche(fiche: RucheCreation):
    ruche = RucheCreation(**fiche.model_dump())  # copie les données reçues dans une nouvelle ruche
    RUCHES.append(ruche)                         # ajoute la ruche à la liste
    return ruche                                 # renvoie la ruche créée

@routeur.delete("/{id_ruche}", status_code=204, dependencies=[Depends(verifier_admin)])
def supprimer_ruches(ruche: RucheCreation = Depends(obtenir_ruche_ou_404)):
    RUCHES.remove(ruche)