from sqlalchemy.orm import Session
from app.modules.clients.models import ClientExpediteur

class ClientRepository:
    @staticmethod
    def create(db: Session, data: dict):
        client = ClientExpediteur(**data)
        db.add(client)
        db.commit()
        db.refresh(client)
        return client

    @staticmethod
    def get_by_id(db: Session, client_id: int):
        return db.query(ClientExpediteur).filter(ClientExpediteur.id == client_id).first()

    @staticmethod
    def get_all(db: Session):
        return db.query(ClientExpediteur).all()

    @staticmethod
    def update(db: Session, client: ClientExpediteur, data: dict):
        for key, value in data.items():
            if value is not None:
                setattr(client, key, value)
        db.commit()
        db.refresh(client)
        return client

    @staticmethod
    def delete(db: Session, client: ClientExpediteur):
        db.delete(client)
        db.commit()