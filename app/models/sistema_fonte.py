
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
    from app.models.sistema_regras import SistemaRegras
    from app.models.fonte_conhecimento import FonteConhecimento


class SistemaFonte(Base):
    __tablename__ = "sistema_fontes"

    __table_args__ = (
        UniqueConstraint(
            "sistema_regras_id",
            "fonte_conhecimento_id",
            name="uq_sistema_fontes_sistema_fonte"
        ),
    )

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    sistema_regras_id: Mapped[int] = mapped_column(
        ForeignKey("sistemas_regras.id", ondelete="RESTRICT"),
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

    sistema_regras: Mapped["SistemaRegras"] = relationship(
        back_populates="fontes"
    )

    fonte_conhecimento: Mapped["FonteConhecimento"] = relationship(
        back_populates="sistemas"
    )

    def __repr__(self):
        return (
            f"SistemaFonte(id={self.id}, "
            f"sistema_regras_id={self.sistema_regras_id}, "
            f"fonte_conhecimento_id={self.fonte_conhecimento_id})"
        )
