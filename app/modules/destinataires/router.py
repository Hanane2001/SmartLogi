from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.modules.destinataires.schemas import DestinataireCreate, DestinataireUpdate, DestinataireResponse
from app.modules.destinataires.service import DestinataireService

router = APIRouter(prefix="/destinataires", tags=["Destinataires"])

@router.post("/", response_model=DestinataireResponse, status_code=status.HTTP_201_CREATED)
def create_destinataire(data: DestinataireCreate, db: Session = Depends(get_db)):
    try:
        return DestinataireService.create_destinataire(db, data)
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/", response_model=list[DestinataireResponse])
def get_destinataires(db: Session = Depends(get_db)):
    return DestinataireService.get_destinataires(db)

@router.get("/{destinataire_id}", response_model=DestinataireResponse)
def get_destinataire(destinataire_id: int, db: Session = Depends(get_db)):
    try:
        return DestinataireService.get_destinataire(db, destinataire_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.put("/{destinataire_id}", response_model=DestinataireResponse)
def update_destinataire(destinataire_id: int, data: DestinataireUpdate, db: Session = Depends(get_db)):
    try:
        return DestinataireService.update_destinataire(db, destinataire_id, data)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.delete("/{destinataire_id}")
def delete_destinataire(destinataire_id: int, db: Session = Depends(get_db)):
    try:
        DestinataireService.delete_destinataire(db, destinataire_id)
        return {"message": "Destinataire supprime avec succes"}
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))