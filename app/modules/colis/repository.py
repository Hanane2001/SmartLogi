from sqlalchemy.orm import Session
from app.modules.colis.models import Colis

class ColisRepository:
    @staticmethod
    def create(db: Session, data: dict):
        colis = Colis(**data)
        db.add(colis)
        db.flush()
        return colis

    @staticmethod
    def get_by_id(db: Session, colis_id: int):
        return db.query(Colis).filter(Colis.id == colis_id).first()

    @staticmethod
    def get_by_tracking_number(db: Session, numero_suivi: str):
        return db.query(Colis).filter(Colis.numero_suivi == numero_suivi).first()

    @staticmethod
    def get_all(db: Session):
        return db.query(Colis).all()

    @staticmethod
    def update(db: Session, colis: Colis, data: dict):
        for key, value in data.items():
            if value is not None:
                setattr(colis, key, value)
        db.commit()
        db.refresh(colis)
        return colis

    @staticmethod
    def delete(db: Session, colis: Colis):
        db.delete(colis)
        db.commit()

    @staticmethod
    def update_statut(db: Session, colis: Colis, statut):
        colis.statut = statut
        db.commit()
        db.refresh(colis)
        return colis