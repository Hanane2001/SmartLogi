from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.modules.clients.schemas import ClientCreate, ClientUpdate, ClientResponse
from app.modules.clients.service import ClientService

router = APIRouter(prefix="/clients", tags=["Clients"])

@router.post("/", response_model=ClientResponse, status_code=status.HTTP_201_CREATED)
def create_client(data: ClientCreate, db: Session = Depends(get_db)):
    try:
        return ClientService.create_client(db, data)
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/", response_model=list[ClientResponse])
def get_clients(db: Session = Depends(get_db)):
    return ClientService.get_clients(db)

@router.get("/{client_id}", response_model=ClientResponse)
def get_client(client_id: int, db: Session = Depends(get_db)):
    try:
        return ClientService.get_client(db, client_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.put("/{client_id}", response_model=ClientResponse)
def update_client(client_id: int, data: ClientUpdate, db: Session = Depends(get_db)):
    try:
        return ClientService.update_client(db, client_id, data)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.delete("/{client_id}")
def delete_client(client_id: int, db: Session = Depends(get_db)):
    try:
        ClientService.delete_client(db, client_id)
        return {"message": "Client supprime avec succes"}
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))