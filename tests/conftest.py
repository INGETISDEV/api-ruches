import pytest

from app_backend import donnees
from app_backend.main import app


@pytest.fixture(autouse=True)
def donnees_propres():
    donnees.RUCHES.clear()
    donnees.RUCHES.extend(donnees.ruches_de_depart())
    donnees.SITES.clear()
    donnees.SITES.extend(donnees.sites_de_depart())
    donnees.MESURES.clear()
    donnees.ALERTES.clear()
    yield
    app.dependency_overrides.clear()
