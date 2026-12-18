from sqlalchemy.orm import Session
from app.modules.zones.repository import ZoneRepository
from app.modules.zones.schemas import ZoneCreate, ZoneUpdate

class ZoneService:
    @staticmethod
    def create_zone(db: Session, data: ZoneCreate):
        return ZoneRepository.create(db, data.model_dump())

    @staticmethod
    def get_zone(db: Session, zone_id: int):
        zone = ZoneRepository.get_by_id(db, zone_id)
        if not zone:
            raise ValueError("Zone introuvable")
        return zone

    @staticmethod
    def get_zones(db: Session):
        return ZoneRepository.get_all(db)

    @staticmethod
    def update_zone(db: Session, zone_id: int, data: ZoneUpdate):
        zone = ZoneService.get_zone(db, zone_id)
        return ZoneRepository.update(db, zone, data.model_dump(exclude_unset=True))

    @staticmethod
    def delete_zone(db: Session, zone_id: int):
        zone = ZoneService.get_zone(db, zone_id)
        ZoneRepository.delete(db, zone)
        return True