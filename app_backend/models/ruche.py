from typing import Literal

from pydantic import BaseModel, Field, field_validator

StatutRuche = Literal["active", "inactive", "maintenance"]


class RucheCreate(BaseModel):
    id: str = Field(..., min_length=3, max_length=30, pattern=r"^[A-Z]{2}-[A-Z]+-\d{3}$")
    id_site: str = Field(..., min_length=2, max_length=20, pattern=r"^[A-Z0-9-]+$")
    cooperative: str = Field(..., min_length=2, max_length=100)
    latitude_ref: float = Field(..., ge=-90.0, le=90.0)
    longitude_ref: float = Field(..., ge=-180.0, le=180.0)
    statut: StatutRuche = "active"
    poids_kg: float = Field(..., gt=0, le=200)

    @field_validator("cooperative")
    @classmethod
    def nettoyer_cooperative(cls, valeur: str) -> str:
        valeur = valeur.strip()
        if not valeur:
            raise ValueError("La coopérative ne peut pas être vide")
        return valeur

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "id": "SN-CASA-019",
                    "id_site": "SN-CASA",
                    "cooperative": "Coop. Kassoumay",
                    "latitude_ref": 12.5845,
                    "longitude_ref": -16.2830,
                    "statut": "active",
                    "poids_kg": 33.5,
                }
            ]
        }
    }


class RucheUpdate(BaseModel):
    statut: StatutRuche | None = None
    poids_kg: float | None = Field(default=None, gt=0, le=200)
    cooperative: str | None = Field(default=None, min_length=2, max_length=100)
    id_site: str | None = Field(
        default=None, min_length=2, max_length=20, pattern=r"^[A-Z0-9-]+$"
    )
    latitude_ref: float | None = Field(default=None, ge=-90.0, le=90.0)
    longitude_ref: float | None = Field(default=None, ge=-180.0, le=180.0)

    @field_validator("cooperative")
    @classmethod
    def nettoyer_cooperative(cls, valeur: str | None) -> str | None:
        if valeur is None:
            return None
        valeur = valeur.strip()
        if not valeur:
            raise ValueError("La coopérative ne peut pas être vide")
        return valeur

    model_config = {
        "json_schema_extra": {
            "examples": [{"statut": "inactive"}]
        }
    }


class RucheResponse(BaseModel):
    id: str
    id_site: str
    cooperative: str
    latitude_ref: float
    longitude_ref: float
    statut: StatutRuche
    poids_kg: float
