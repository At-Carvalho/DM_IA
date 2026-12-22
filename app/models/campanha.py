
from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import (
    Boolean,
    DateTime,
    ForeignKey,
    Integer,
    String,
    Text,
    func,
    true
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base

if TYPE_CHECKING:
    from app.models.participacao import Participacao
    from app.models.sistema_regras import SistemaRegras
    from app.models.campanha_fonte import CampanhaFonte


class Campanha(Base):
    __tablename__ = "campanhas"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    nome: Mapped[str] = mapped_column(
        String(120),
        nullable=False
    )

    descricao: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    sistema_regras_id: Mapped[int] = mapped_column(
        ForeignKey("sistemas_regras.id", ondelete="RESTRICT"),
        nullable=False
    )

    cenario: Mapped[str | None] = mapped_column(
        String(120),
        nullable=True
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

    participacoes: Mapped[list["Participacao"]] = relationship(
        back_populates="campanha"
    )

    sistema_regras: Mapped["SistemaRegras"] = relationship(
        back_populates="campanhas"
    )

    fontes: Mapped[list["CampanhaFonte"]] = relationship(
        back_populates="campanha"
    )

    def __repr__(self):
        return (
            f"Campanha(id={self.id}, "
            f"nome={self.nome!r}, "
            f"sistema_regras_id={self.sistema_regras_id})"
        )
