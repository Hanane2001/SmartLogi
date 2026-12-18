from sqlalchemy.orm import Session
from app.modules.livreurs.models import Livreur

class LivreurRepository:
    @staticmethod
    def create(db: Session, data: dict):
        livreur = Livreur(**data)
        db.add(livreur)
        db.commit()
        db.refresh(livreur)
        return livreur

    @staticmethod
    def get_by_id(db: Session, livreur_id: int):
        return db.query(Livreur).filter(Livreur.id == livreur_id).first()

    @staticmethod
    def get_all(db: Session):
        return db.query(Livreur).all()

    @staticmethod
    def update(db: Session, livreur: Livreur, data: dict):
        for key, value in data.items():
            if value is not None:
                setattr(livreur, key, value)
        db.commit()
        db.refresh(livreur)
        return livreur

    @staticmethod
    def delete(db: Session, livreur: Livreur):
        db.delete(livreur)
        db.commit()