from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.modules.livreurs.schemas import (
    LivreurCreate,
    LivreurUpdate,
    LivreurResponse
)
from app.modules.livreurs.service import LivreurService

router = APIRouter(prefix="/livreurs", tags=["Livreurs"])


@router.post("/", response_model=LivreurResponse, status_code=status.HTTP_201_CREATED)
def create_livreur(data: LivreurCreate, db: Session = Depends(get_db)):
    try:
        return LivreurService.create_livreur(db, data)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/", response_model=list[LivreurResponse])
def get_livreurs(db: Session = Depends(get_db)):
    return LivreurService.get_livreurs(db)

@router.get("/{livreur_id}", response_model=LivreurResponse)
def get_livreur(livreur_id: int, db: Session = Depends(get_db)):
    try:
        return LivreurService.get_livreur(db, livreur_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.put("/{livreur_id}", response_model=LivreurResponse)
def update_livreur(livreur_id: int, data: LivreurUpdate, db: Session = Depends(get_db)):
    try:
        return LivreurService.update_livreur(db, livreur_id, data)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.delete("/{livreur_id}")
def delete_livreur(livreur_id: int, db: Session = Depends(get_db)):
    try:
        LivreurService.delete_livreur(db, livreur_id)
        return {"message": "Livreur supprimé avec succès"}
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))