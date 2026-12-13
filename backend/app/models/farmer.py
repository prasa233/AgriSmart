

from sqlalchemy import String, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base


class Farmer(Base):
    __tablename__ = "farmers"

    id: Mapped[int] = mapped_column(
        Integer, primary_key=True, index=True
    )

    full_name: Mapped[str] = mapped_column(
        String(100), nullable=False
    )

    phone: Mapped[str] = mapped_column(
        String(15), unique=True, nullable=False
    )

    email: Mapped[str | None] = mapped_column(
        String(120), unique=True, nullable=True
    )

    village: Mapped[str | None] = mapped_column(
        String(100), nullable=True
    )

    district: Mapped[str | None] = mapped_column(
        String(100), nullable=True
    )

    state: Mapped[str | None] = mapped_column(
        String(100), nullable=True
    )

    password_hash: Mapped[str | None] = mapped_column(
        String(255), nullable=True
    )

    farms: Mapped[list["Farm"]] = relationship(
        back_populates="farmer",
        cascade="all, delete-orphan"
    )
