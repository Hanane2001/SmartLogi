from sqlalchemy.orm import Session
from app.modules.zones.models import Zone

class ZoneRepository:
    @staticmethod
    def create(db: Session, data: dict):
        zone = Zone(**data)
        db.add(zone)
        db.commit()
        db.refresh(zone)
        return zone

    @staticmethod
    def get_by_id(db: Session, zone_id: int):
        return db.query(Zone).filter(Zone.id == zone_id).first()

    @staticmethod
    def get_all(db: Session):
        return db.query(Zone).all()

    @staticmethod
    def update(db: Session, zone: Zone, data: dict):
        for key, value in data.items():
            if value is not None:
                setattr(zone, key, value)
        db.commit()
        db.refresh(zone)
        return zone

    @staticmethod
    def delete(db: Session, zone: Zone):
        db.delete(zone)
        db.commit()