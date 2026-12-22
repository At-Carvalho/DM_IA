
from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import (
    DateTime,
    ForeignKey,
    Integer,
    String,
    Text,
    func
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base

if TYPE_CHECKING:
    from app.models.participacao import Participacao


class Personagem(Base):
    __tablename__ = "personagens"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    participacao_id: Mapped[int] = mapped_column(
        ForeignKey("participacoes.id", ondelete="RESTRICT"),
        nullable=False
    )

    nome: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    raca: Mapped[str | None] = mapped_column(
        String(80),
        nullable=True
    )

    classe: Mapped[str | None] = mapped_column(
        String(80),
        nullable=True
    )

    nivel: Mapped[int] = mapped_column(
        Integer,
        default=1,
        nullable=False
    )

    historia: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    status: Mapped[str] = mapped_column(
        String(20),
        default="ativo",
        nullable=False
    )

    criado_em: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    participacao: Mapped["Participacao"] = relationship(
        back_populates="personagens"
    )

    def __repr__(self):
        return (
            f"Personagem(id={self.id}, "
            f"nome={self.nome!r}, "
            f"participacao_id={self.participacao_id})"
        )
