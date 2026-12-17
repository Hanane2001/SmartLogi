from sqlalchemy import Integer, String, Float, ForeignKey, Enum as SQLAlchemyEnum, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import datetime, timezone
from app.core.database import Base
from app.common.enums import StatutColis, PrioriteColis

class Colis(Base):
    __tablename__ = "colis"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    numero_suivi: Mapped[str] = mapped_column(String(50), unique=True, nullable=False, index=True)
    description: Mapped[str] = mapped_column(String(255), nullable=False)
    poids: Mapped[float] = mapped_column(Float, nullable=False)
    statut: Mapped[StatutColis] = mapped_column(SQLAlchemyEnum(StatutColis), default=StatutColis.CREATION, nullable=False)
    priorite: Mapped[PrioriteColis] = mapped_column(SQLAlchemyEnum(PrioriteColis), default=PrioriteColis.NORMALE, nullable=False)
    ville_destination: Mapped[str] = mapped_column(String(100), nullable=False)
    id_livreur: Mapped[int | None] = mapped_column(ForeignKey("livreurs.id"), nullable=True)
    id_client_expediteur: Mapped[int] = mapped_column(ForeignKey("clients_expediteurs.id"), nullable=False)
    id_destinataire: Mapped[int] = mapped_column(ForeignKey("destinataires.id"), nullable=False)
    id_zone: Mapped[int] = mapped_column(ForeignKey("zones.id"), nullable=False)
    chemin_preuve_livraison: Mapped[str | None] = mapped_column(String(255), nullable=True)
    date_creation: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False)
    livreur = relationship("Livreur", back_populates="colis")
    client_expediteur = relationship("ClientExpediteur", back_populates="colis")
    destinataire = relationship("Destinataire", back_populates="colis")
    zone = relationship("Zone", back_populates="colis")
    historique = relationship("HistoriqueLivraison", back_populates="colis", cascade="all, delete-orphan")