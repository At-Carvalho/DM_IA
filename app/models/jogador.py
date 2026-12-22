
from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import BigInteger, Boolean, DateTime, Integer, String, func, true
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base

if TYPE_CHECKING:
    from app.models.participacao import Participacao


class Jogador(Base):
    __tablename__ = "jogadores"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    nome_exibicao: Mapped[str] = mapped_column(
        String(80),
        nullable=False
    )

    discord_user_id: Mapped[int | None] = mapped_column(
        BigInteger,
        unique=True,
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

    participacoes: Mapped[list["Participacao"]] = relationship(
        back_populates="jogador"
    )

    def __repr__(self):
        return f"Jogador(id={self.id}, nome={self.nome_exibicao!r})"
