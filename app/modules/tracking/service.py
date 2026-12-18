from sqlalchemy.orm import Session
from app.modules.tracking.repository import TrackingRepository
from app.modules.colis.repository import ColisRepository
from app.modules.tracking.schemas import HistoriqueCreate

class TrackingService:
    @staticmethod
    def get_historique(db: Session, colis_id: int):
        colis = ColisRepository.get_by_id(db, colis_id)
        if not colis:
            raise ValueError("Colis introuvable")
        return TrackingRepository.get_by_colis_id(db, colis_id)