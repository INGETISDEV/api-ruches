from pydantic import BaseModel, Field, field_validator


class SiteCreate(BaseModel):
    id: str = Field(..., min_length=2, max_length=20, pattern=r"^[A-Z0-9-]+$")
    nom: str = Field(..., min_length=2, max_length=100)
    pays: str = Field(..., min_length=2, max_length=100)
    climat: str = Field(..., min_length=2, max_length=100)

    @field_validator("id", "nom", "pays", "climat")
    @classmethod
    def nettoyer_chaine(cls, valeur: str) -> str:
        valeur = valeur.strip()
        if not valeur:
            raise ValueError("Ce champ ne peut pas être vide")
        return valeur

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "id": "SN-DAK",
                    "nom": "Dakar",
                    "pays": "Sénégal",
                    "climat": "soudano-sahélien",
                }
            ]
        }
    }


class SiteResponse(BaseModel):
    id: str
    nom: str
    pays: str
    climat: str
