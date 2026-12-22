
from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import (
    Boolean,
    DateTime,
    Integer,
    String,
    Text,
    func,
    true
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base

if TYPE_CHECKING:
    from app.models.sistema_fonte import SistemaFonte
    from app.models.campanha_fonte import CampanhaFonte


class FonteConhecimento(Base):
    __tablename__ = "fontes_conhecimento"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    nome: Mapped[str] = mapped_column(
        String(200),
        nullable=False
    )

    tipo: Mapped[str] = mapped_column(
        String(50),
        nullable=False
    )

    descricao: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    caminho_arquivo: Mapped[str | None] = mapped_column(
        String(500),
        nullable=True
    )

    versao: Mapped[str | None] = mapped_column(
        String(50),
        nullable=True
    )

    criado_em: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    ativo: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        server_default=true(),
        nullable=False
    )

    sistemas: Mapped[list["SistemaFonte"]] = relationship(
        back_populates="fonte_conhecimento"
    )

    campanhas: Mapped[list["CampanhaFonte"]] = relationship(
        back_populates="fonte_conhecimento"
    )

    def __repr__(self):
        return (
            f"FonteConhecimento(id={self.id}, "
            f"nome={self.nome!r}, "
            f"tipo={self.tipo!r})"
        )
