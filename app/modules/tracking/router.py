from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.modules.tracking.service import TrackingService
from app.modules.tracking.schemas import HistoriqueResponse

router = APIRouter(prefix="/tracking", tags=["Tracking"])

@router.get("/{colis_id}/historique", response_model=list[HistoriqueResponse])
def get_historique(colis_id: int, db: Session = Depends(get_db)):
    try:
        return TrackingService.get_historique(db, colis_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))