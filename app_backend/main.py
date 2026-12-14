from fastapi import FastAPI, status

from app_backend.routes import mesures_router, ruches_router, sites_router

app = FastAPI(
    title="API Ruches",
    description="API de suivi des sites et des ruches",
    version="0.1.0",
)

app.include_router(sites_router)
app.include_router(ruches_router)
app.include_router(mesures_router)


@app.get("/", tags=["Système"], status_code=status.HTTP_200_OK)
def lire_racine():
    return {"message": "Bienvenue sur l'API Ruches"}


@app.get("/health", tags=["Système"], status_code=status.HTTP_200_OK)
def sante():
    return {"status": "Healthy"}
