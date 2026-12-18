from sqlalchemy.orm import Session
from app.modules.destinataires.repository import DestinataireRepository
from app.modules.destinataires.schemas import DestinataireCreate, DestinataireUpdate

class DestinataireService:
    @staticmethod
    def create_destinataire(db: Session, data: DestinataireCreate):
        return DestinataireRepository.create(db, data.model_dump())

    @staticmethod
    def get_destinataire(db: Session, destinataire_id: int):
        destinataire = DestinataireRepository.get_by_id(db, destinataire_id)
        if not destinataire:
            raise ValueError("Destinataire introuvable")
        return destinataire

    @staticmethod
    def get_destinataires(db: Session):
        return DestinataireRepository.get_all(db)

    @staticmethod
    def update_destinataire(db: Session, destinataire_id: int, data: DestinataireUpdate):
        destinataire = DestinataireService.get_destinataire(db, destinataire_id)
        return DestinataireRepository.update(db, destinataire, data.model_dump(exclude_unset=True))

    @staticmethod
    def delete_destinataire(db: Session, destinataire_id: int):
        destinataire = DestinataireService.get_destinataire(db, destinataire_id)
        DestinataireRepository.delete(db, destinataire)
        return True