from datetime import datetime, timezone
from typing import Literal

from pydantic import BaseModel, Field

NiveauAlerte = Literal["info", "warning", "critique"]


class Alerte(BaseModel):
    id_ruche: str = Field(..., min_length=3, max_length=30)
    type_alerte: str = Field(..., min_length=2, max_length=50)
    niveau: NiveauAlerte = "warning"
    message: str = Field(..., min_length=2, max_length=255)
    horodatage: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    traitee: bool = False
