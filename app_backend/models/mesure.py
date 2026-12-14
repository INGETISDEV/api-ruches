from datetime import datetime, timezone

from pydantic import BaseModel, Field


class MesureCreate(BaseModel):
    id_ruche: str = Field(..., min_length=3, max_length=30, pattern=r"^[A-Z]{2}-[A-Z]+-\d{3}$")
    horodatage: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    temperature_c: float = Field(..., ge=-20.0, le=60.0)
    humidite_pct: float = Field(..., ge=0.0, le=100.0)
    poids_kg: float = Field(..., gt=0.0, le=200.0)
    batterie_pct: int = Field(..., ge=0, le=100)
    frequence_hz: float | None = Field(default=None, ge=0.0, le=2000.0)

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "id_ruche": "SN-CASA-014",
                    "temperature_c": 34.8,
                    "humidite_pct": 62.5,
                    "poids_kg": 34.6,
                    "batterie_pct": 88,
                    "frequence_hz": 245.0,
                }
            ]
        }
    }


class MesureResponse(BaseModel):
    id: int
    id_ruche: str
    horodatage: datetime
    temperature_c: float
    humidite_pct: float
    poids_kg: float
    batterie_pct: int
    frequence_hz: float | None = None
