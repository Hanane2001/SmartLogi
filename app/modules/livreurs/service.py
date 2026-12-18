from sqlalchemy.orm import Session
from app.modules.livreurs.repository import LivreurRepository
from app.modules.livreurs.schemas import LivreurCreate, LivreurUpdate
from app.modules.zones.repository import ZoneRepository

class LivreurService:
    @staticmethod
    def create_livreur(db: Session, data: LivreurCreate):
        # Vérifier si la zone existe
        zone = ZoneRepository.get_by_id(db, data.id_zone)
        if not zone:
            raise ValueError("Zone introuvable")
        return LivreurRepository.create(db, data.model_dump())

    @staticmethod
    def get_livreur(db: Session, livreur_id: int):
        livreur = LivreurRepository.get_by_id(db, livreur_id)
        if not livreur:
            raise ValueError("Livreur introuvable")
        return livreur

    @staticmethod
    def get_livreurs(db: Session):
        return LivreurRepository.get_all(db)

    @staticmethod
    def update_livreur(db: Session, livreur_id: int, data: LivreurUpdate):
        livreur = LivreurService.get_livreur(db, livreur_id)
        update_data = data.model_dump(exclude_unset=True)
        if "id_zone" in update_data and update_data["id_zone"] is not None:
            zone = ZoneRepository.get_by_id(db, update_data["id_zone"])
            if not zone:
                raise ValueError("Zone introuvable")
        return LivreurRepository.update(db, livreur, update_data)

    @staticmethod
    def delete_livreur(db: Session, livreur_id: int):
        livreur = LivreurService.get_livreur(db, livreur_id)
        LivreurRepository.delete(db, livreur)
        return True