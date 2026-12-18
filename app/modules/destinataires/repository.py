from sqlalchemy.orm import Session
from app.modules.destinataires.models import Destinataire

class DestinataireRepository:
    @staticmethod
    def create(db: Session, data: dict):
        destinataire = Destinataire(**data)
        db.add(destinataire)
        db.commit()
        db.refresh(destinataire)
        return destinataire

    @staticmethod
    def get_by_id(db: Session, destinataire_id: int):
        return db.query(Destinataire).filter(Destinataire.id == destinataire_id).first()

    @staticmethod
    def get_all(db: Session):
        return db.query(Destinataire).all()

    @staticmethod
    def update(db: Session, destinataire: Destinataire, data: dict):
        for key, value in data.items():
            if value is not None:
                setattr(destinataire, key, value)
        db.commit()
        db.refresh(destinataire)
        return destinataire

    @staticmethod
    def delete(db: Session, destinataire: Destinataire):
        db.delete(destinataire)
        db.commit()