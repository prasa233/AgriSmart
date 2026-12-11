
from sqlalchemy import String, Integer, ForeignKey, Date
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import date

from app.database.base import Base


class Crop(Base):
    __tablename__ = "crops"

    id: Mapped[int] = mapped_column(
        Integer, primary_key=True, index=True
    )
    crop_name: Mapped[str] = mapped_column(
        String(100), nullable=False
    )
    season: Mapped[str | None] = mapped_column(
        String(50), nullable=True
    )
    sowing_date: Mapped[date | None] = mapped_column(
        Date, nullable=True
    )
    harvest_date: Mapped[date | None] = mapped_column(
        Date, nullable=True
    )

    farm_id: Mapped[int] = mapped_column(
        ForeignKey("farms.id"),
        nullable=False
    )

    farm: Mapped["Farm"] = relationship(
        back_populates="crops"
    )
