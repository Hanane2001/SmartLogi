from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field
from app.common.enums import StatutColis

class HistoriqueCreate(BaseModel):
    id_colis: int = Field(gt=0)
    statut: StatutColis
    commentaire: str | None = Field(default=None, max_length=255)

class HistoriqueResponse(BaseModel):
    id: int
    id_colis: int
    statut: StatutColis
    date_changement: datetime
    commentaire: str | None
    model_config = ConfigDict(from_attributes=True)