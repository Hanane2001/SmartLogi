from sqlalchemy.orm import Session
from app.modules.tracking.models import HistoriqueLivraison

class TrackingRepository:
    @staticmethod
    def create(db: Session, data: dict):
        historique = HistoriqueLivraison(**data)
        db.add(historique)
        db.commit()
        db.refresh(historique)
        return historique

    @staticmethod
    def get_by_colis_id(db: Session, colis_id: int):
        return db.query(HistoriqueLivraison).filter(HistoriqueLivraison.id_colis == colis_id).order_by(HistoriqueLivraison.date_changement.asc()).all()