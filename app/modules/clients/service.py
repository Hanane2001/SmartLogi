from sqlalchemy.orm import Session
from app.modules.clients.repository import ClientRepository
from app.modules.clients.schemas import ClientCreate, ClientUpdate

class ClientService:
    @staticmethod
    def create_client(db: Session, data: ClientCreate):
        return ClientRepository.create(db, data.model_dump())

    @staticmethod
    def get_client(db: Session, client_id: int):
        client = ClientRepository.get_by_id(db, client_id)
        if not client:
            raise ValueError("Client introuvable")
        return client

    @staticmethod
    def get_clients(db: Session):
        return ClientRepository.get_all(db)

    @staticmethod
    def update_client(db: Session, client_id: int, data: ClientUpdate):
        client = ClientService.get_client(db, client_id)
        return ClientRepository.update(db, client, data.model_dump(exclude_unset=True))

    @staticmethod
    def delete_client(db: Session, client_id: int):
        client = ClientService.get_client(db, client_id)
        ClientRepository.delete(db, client)
        return True