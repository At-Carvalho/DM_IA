
from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import (
    Boolean,
    DateTime,
    ForeignKey,
    Integer,
    UniqueConstraint,
    func,
    true
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base

if TYPE_CHECKING:
    from app.models.jogador import Jogador
    from app.models.campanha import Campanha
    from app.models.personagem import Personagem


class Participacao(Base):
    __tablename__ = "participacoes"

    __table_args__ = (
        UniqueConstraint(
            "jogador_id",
            "campanha_id",
            name="uq_participacoes_jogador_campanha"
        ),
    )

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    jogador_id: Mapped[int] = mapped_column(
        ForeignKey("jogadores.id", ondelete="RESTRICT"),
        nullable=False
    )

    campanha_id: Mapped[int] = mapped_column(
        ForeignKey("campanhas.id", ondelete="RESTRICT"),
        nullable=False
    )

    criada_em: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    ativa: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        server_default=true(),
        nullable=False
    )

    jogador: Mapped["Jogador"] = relationship(
        back_populates="participacoes"
    )

    campanha: Mapped["Campanha"] = relationship(
        back_populates="participacoes"
    )

    personagens: Mapped[list["Personagem"]] = relationship(
        back_populates="participacao"
    )

    def __repr__(self):
        return (
            f"Participacao(id={self.id}, "
            f"jogador_id={self.jogador_id}, "
            f"campanha_id={self.campanha_id})"
        )
