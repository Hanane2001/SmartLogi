from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.modules.zones.schemas import ZoneCreate, ZoneUpdate, ZoneResponse
from app.modules.zones.service import ZoneService

router = APIRouter(prefix="/zones", tags=["Zones"])

@router.post("/", response_model=ZoneResponse, status_code=status.HTTP_201_CREATED)
def create_zone(data: ZoneCreate, db: Session = Depends(get_db)):
    try:
        return ZoneService.create_zone(db, data)
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/", response_model=list[ZoneResponse])
def get_zones(db: Session = Depends(get_db)):
    return ZoneService.get_zones(db)

@router.get("/{zone_id}", response_model=ZoneResponse)
def get_zone(zone_id: int, db: Session = Depends(get_db)):
    try:
        return ZoneService.get_zone(db, zone_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.put("/{zone_id}", response_model=ZoneResponse)
def update_zone(zone_id: int, data: ZoneUpdate, db: Session = Depends(get_db)):
    try:
        return ZoneService.update_zone(db, zone_id, data)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.delete("/{zone_id}")
def delete_zone(zone_id: int, db: Session = Depends(get_db)):
    try:
        ZoneService.delete_zone(db, zone_id)
        return {"message": "Zone supprimee avec succes"}
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))