from sqlalchemy.orm import Session
from app.modules.colis.repository import ColisRepository
from app.modules.colis.schemas import ColisCreate, ColisUpdate
from app.modules.clients.repository import ClientRepository
from app.modules.destinataires.repository import DestinataireRepository
from app.modules.zones.repository import ZoneRepository
from app.modules.livreurs.repository import LivreurRepository
from app.utils.tracking_number import generate_tracking_number
from app.modules.tracking.models import HistoriqueLivraison
from app.common.enums import StatutColis

class ColisService:
    @staticmethod
    def create_colis(db: Session, data: ColisCreate):
        try:
            client = ClientRepository.get_by_id(db, data.id_client_expediteur)
            if not client:
                raise ValueError("Client expediteur introuvable")
            destinataire = DestinataireRepository.get_by_id(db, data.id_destinataire)
            if not destinataire:
                raise ValueError("Destinataire introuvable")
            zone = ZoneRepository.get_by_id(db, data.id_zone)
            if not zone:
                raise ValueError("Zone introuvable")
            colis_data = data.model_dump()
            colis_data["numero_suivi"] = generate_tracking_number()
            colis = ColisRepository.create(db, colis_data)
            historique = HistoriqueLivraison(id_colis=colis.id, statut=StatutColis.CREATION, commentaire="Creation du colis")
            db.add(historique)
            db.commit()
            db.refresh(colis)
            return colis
        except Exception:
            db.rollback()
            raise

    @staticmethod
    def get_colis(db: Session, colis_id: int):
        colis = ColisRepository.get_by_id(db, colis_id)
        if not colis:
            raise ValueError("Colis introuvable")
        return colis

    @staticmethod
    def get_colis_by_tracking(db: Session, numero_suivi: str):
        colis = ColisRepository.get_by_tracking_number(db, numero_suivi)
        if not colis:
            raise ValueError("Numero de suivi introuvable")
        return colis

    @staticmethod
    def get_all_colis(db: Session):
        return ColisRepository.get_all(db)

    @staticmethod
    def update_colis(db: Session, colis_id: int, data: ColisUpdate):
        colis = ColisService.get_colis(db, colis_id)
        return ColisRepository.update(db, colis, data.model_dump(exclude_unset=True))

    @staticmethod
    def delete_colis(db: Session, colis_id: int):
        colis = ColisService.get_colis(db, colis_id)
        ColisRepository.delete(db, colis)
        return True

    @staticmethod
    def affecter_livreur(db: Session, colis_id: int, id_livreur: int):
        colis = ColisService.get_colis(db, colis_id)
        livreur = LivreurRepository.get_by_id(db, id_livreur)
        if not livreur:
            raise ValueError("Livreur introuvable")
        if colis.id_zone != livreur.id_zone:
            raise ValueError("Le livreur et le colis doivent appartenir a la meme zone")
        return ColisRepository.update(db, colis, {"id_livreur": id_livreur})

    @staticmethod
    def update_statut(db: Session, colis_id: int, statut: StatutColis):
        try:
            colis = ColisService.get_colis(db, colis_id)
            colis.statut = statut
            historique = HistoriqueLivraison(id_colis=colis.id, statut=statut, commentaire=f"Changement du statut vers {statut.value}")
            db.add(historique)
            db.commit()
            db.refresh(colis)
            return colis
        except Exception:
            db.rollback()
            raise