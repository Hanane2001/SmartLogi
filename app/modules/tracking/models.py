from datetime import datetime, timezone
from sqlalchemy import Integer, String, ForeignKey, DateTime, Enum as SQLAlchemyEnum
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.core.database import Base
from app.common.enums import StatutColis

class HistoriqueLivraison(Base):
    __tablename__ = "historiques_livraison"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    id_colis: Mapped[int] = mapped_column(ForeignKey("colis.id"), nullable=False)
    statut: Mapped[StatutColis] = mapped_column(SQLAlchemyEnum(StatutColis), nullable=False)
    date_changement: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False)
    commentaire: Mapped[str | None] = mapped_column(String(255), nullable=True)
    colis = relationship("Colis", back_populates="historique")