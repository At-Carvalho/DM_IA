
from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import (
    DateTime,
    ForeignKey,
    Integer,
    UniqueConstraint,
    func
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base

if TYPE_CHECKING:
    from app.models.campanha import Campanha
    from app.models.fonte_conhecimento import FonteConhecimento


class CampanhaFonte(Base):
    __tablename__ = "campanha_fontes"

    __table_args__ = (
        UniqueConstraint(
            "campanha_id",
            "fonte_conhecimento_id",
            name="uq_campanha_fontes_campanha_fonte"
        ),
    )

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    campanha_id: Mapped[int] = mapped_column(
        ForeignKey("campanhas.id", ondelete="RESTRICT"),
        nullable=False
    )

    fonte_conhecimento_id: Mapped[int] = mapped_column(
        ForeignKey("fontes_conhecimento.id", ondelete="RESTRICT"),
        nullable=False
    )

    associada_em: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    campanha: Mapped["Campanha"] = relationship(
        back_populates="fontes"
    )

    fonte_conhecimento: Mapped["FonteConhecimento"] = relationship(
        back_populates="campanhas"
    )

    def __repr__(self):
        return (
            f"CampanhaFonte(id={self.id}, "
            f"campanha_id={self.campanha_id}, "
            f"fonte_conhecimento_id={self.fonte_conhecimento_id})"
        )
