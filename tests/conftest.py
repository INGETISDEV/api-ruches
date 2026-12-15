import pytest

from app import donnees
from app.main import app

@pytest.fixture(autouse=True)
def donnees_propres():
    donnees.RUCHES.clear()
    donnees.RUCHES.extend(donnees.ruches_de_depart())
    donnees.SITES.clear()
    donnees.SITES.extend(donnees.sites_de_depart())
    donnees.MESURES.clear()
    donnees.ALERTES.clear()
    yield # ici commence l'execution du test

    app.dependency_overrides.clear() # apres test, on annule toute les dependances.