from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field
from app.common.enums import StatutColis, PrioriteColis

class ColisCreate(BaseModel):
    description: str = Field(min_length=3, max_length=255)
    poids: float = Field(gt=0) # gt => greater than (>)
    priorite: PrioriteColis = PrioriteColis.NORMALE
    ville_destination: str = Field(min_length=2, max_length=100)
    id_client_expediteur: int = Field(gt=0)
    id_destinataire: int = Field(gt=0)
    id_zone: int = Field(gt=0)

class ColisUpdate(BaseModel):
    description: str | None = Field(default=None, min_length=3, max_length=255)
    poids: float | None = Field(default=None, gt=0)
    priorite: PrioriteColis | None = None
    ville_destination: str | None = Field(default=None, min_length=2, max_length=100)

class ColisResponse(BaseModel):
    id: int
    numero_suivi: str
    description: str
    poids: float
    statut: StatutColis
    priorite: PrioriteColis
    ville_destination: str
    id_livreur: int | None
    id_client_expediteur: int
    id_destinataire: int
    id_zone: int
    chemin_preuve_livraison: str | None
    date_creation: datetime
    model_config = ConfigDict(from_attributes=True)

class AffectationLivreur(BaseModel):
    id_livreur: int = Field(gt=0)

class ColisStatutUpdate(BaseModel):
    statut: StatutColis