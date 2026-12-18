from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.modules.colis.schemas import ColisCreate, ColisUpdate, ColisResponse, AffectationLivreur, ColisStatutUpdate
from app.modules.colis.service import ColisService

router = APIRouter(prefix="/colis", tags=["Colis"])

@router.post("/", response_model=ColisResponse, status_code=status.HTTP_201_CREATED)
def create_colis(data: ColisCreate, db: Session = Depends(get_db)):
    try:
        return ColisService.create_colis(db, data)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.get("/", response_model=list[ColisResponse])
def get_all_colis(db: Session = Depends(get_db)):
    return ColisService.get_all_colis(db)

@router.get("/tracking/{numero_suivi}", response_model=ColisResponse)
def get_colis_by_tracking(numero_suivi: str, db: Session = Depends(get_db)):
    try:
        return ColisService.get_colis_by_tracking(db, numero_suivi)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.get("/{colis_id}", response_model=ColisResponse)
def get_colis(colis_id: int, db: Session = Depends(get_db)):
    try:
        return ColisService.get_colis(db, colis_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.put("/{colis_id}", response_model=ColisResponse)
def update_colis(colis_id: int, data: ColisUpdate, db: Session = Depends(get_db)):
    try:
        return ColisService.update_colis(db, colis_id, data)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.put("/{colis_id}/affectation", response_model=ColisResponse)
def affecter_livreur(colis_id: int, data: AffectationLivreur, db: Session = Depends(get_db)):
    try:
        return ColisService.affecter_livreur(db, colis_id, data.id_livreur)
    except ValueError as e:
        message = str(e)
        code = 400 if "même zone" in message else 404
        raise HTTPException(status_code=code, detail=message)

@router.put("/{colis_id}/statut", response_model=ColisResponse)
def update_statut(colis_id: int, data: ColisStatutUpdate, db: Session = Depends(get_db)):
    try:
        return ColisService.update_statut(db, colis_id, data.statut)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    
@router.delete("/{colis_id}")
def delete_colis(colis_id: int, db: Session = Depends(get_db)):
    try:
        ColisService.delete_colis(db, colis_id)
        return {"message": "Colis supprimé avec succès"}
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
