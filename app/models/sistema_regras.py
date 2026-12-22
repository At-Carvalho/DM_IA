
from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import (
    Boolean,
    DateTime,
    Integer,
    String,
    Text,
    UniqueConstraint,
    func,
    true
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base

if TYPE_CHECKING:
    from app.models.campanha import Campanha
    from app.models.sistema_fonte import SistemaFonte


class SistemaRegras(Base):
    __tablename__ = "sistemas_regras"

    __table_args__ = (
        UniqueConstraint(
            "nome",
            "versao",
            name="uq_sistemas_regras_nome_versao"
        ),
    )

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    nome: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    versao: Mapped[str] = mapped_column(
        String(50),
        nullable=False
    )

    descricao: Mapped[str | None] = mapped_column(
        Text,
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

    campanhas: Mapped[list["Campanha"]] = relationship(
        back_populates="sistema_regras"
    )

    fontes: Mapped[list["SistemaFonte"]] = relationship(
        back_populates="sistema_regras"
    )

    def __repr__(self):
        return (
            f"SistemaRegras(id={self.id}, "
            f"nome={self.nome!r}, "
            f"versao={self.versao!r})"
        )
