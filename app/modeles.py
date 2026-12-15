from pydantic import BaseModel, Field
from enum import Enum
from datetime import datetime

### RUCHES MODELES ###
MOTIF_ID_SITE = r"^[A-Z]{2}-[A-Z]{3,4}$"
MOTIF_ID_RUCHE= r"^[A-Z]{2}-[A-Z]{3,4}-\d{3}"

class StatutRuche(str, Enum):
    active = "active"
    inactive = "inactive"
    
class RucheCreation(BaseModel):
    id: str = Field(pattern=MOTIF_ID_RUCHE, examples=["SN-CASA-014"])
    id_site: str = Field(pattern=MOTIF_ID_SITE, examples=["SN-CASA"])
    cooperative: str = Field(min_length=2, max_length=40, examples=["Coop. Kassoumay"] )
    latitude_ref: float = Field(ge=-90, le=90, examples=[-16.2833])
    longitude_ref: float =  Field(ge=-180, le=180, examples=[-16.2833])
    statut: StatutRuche = StatutRuche.active
    poids_kg: float = Field(ge=0, le=150, examples=[35.3])

class RucheReponse(BaseModel):
    id: str
    id_site: str
    cooperative: str
    latitude_ref: float
    longitude_ref: float
    statut: StatutRuche
    poids_kg: float

class SiteCreation(BaseModel):
    id: str = Field(pattern=MOTIF_ID_SITE, examples=["SN-CASA"])
    nom: str
    pays: str
    climat: str

class SiteReponse(BaseModel):
    id: str
    nom: str
    pays: str
    climat: str

## MESURES MODELES
class Mesure(BaseModel):
    id_ruche: str
    horodatage: datetime
    poids_kg: float = Field(ge=0, le=150)
    temp_interne_c: float = Field(ge=0, le=60)
    humidite_pct: float = Field(ge=0, le=100)
    batterie_pct: int = Field(ge=0, le=100)

class TypeAlerte(str, Enum):
    essaimage = "essaimage possible"
    temperature = "temperature"

class Alerte(BaseModel):
    id_ruche: str
    type: TypeAlerte
    message: str
    creee_le: datetime
    traitee: bool = False