import pytest
from app import donnees

from app.main import app

@pytest.fixture(autouse=True)
def donnees_propres():
    
    donnees.RUCHES.clear()
    donnees.RUCHES.extend()
    donnees.SITES.clear()
    donnees.SITES.extend()
    donnees.MESURES.clear()
    donnees.ALERTES.clear()
    yield
    app.dependency_overrides.clear()


    
