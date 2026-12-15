from fastapi import FastAPI, Depends, HTTPException

app = FastAPI()


# Vérifier le rôle de l'utilisateur
def verifier_apiculteur(role: str = "apiculteur"):
    if role != "apiculteur":
        raise HTTPException(
            status_code=403,
            detail="Accès réservé aux apiculteurs"
        )


def verifier_administrateur(role: str = "administrateur"):
    if role != "administrateur":
        raise HTTPException(
            status_code=403,
            detail="Accès réservé aux administrateurs"
        )

    
# QUESTION 1 : Créer une ruche
@app.post("/ruches")
def creer_ruche(
    autorisation: None = Depends(verifier_apiculteur)
):
    return {"message": "Ruche créée avec succès"}


# QUESTION 2 : Créer un site
@app.post("/sites")
def creer_site(
    autorisation: None = Depends(verifier_administrateur)
):
    return {"message": "Site créé avec succès"}


# QUESTION 3 : Supprimer un site
@app.delete("/sites/{site_id}")
def supprimer_site(
    site_id: int,
    autorisation: None = Depends(verifier_administrateur)
):
    return {"message": f"Site {site_id} supprimé"}
