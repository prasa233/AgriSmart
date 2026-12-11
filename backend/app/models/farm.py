
from sqlalchemy import String, Integer, Float, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base


class Farm(Base):
    __tablename__ = "farms"

    id: Mapped[int] = mapped_column(
        Integer, primary_key=True, index=True
    )
    farm_name: Mapped[str] = mapped_column(
        String(100), nullable=False
    )
    location: Mapped[str] = mapped_column(
        String(200), nullable=False
    )
    area_acres: Mapped[float] = mapped_column(
        Float, nullable=False
    )

    farmer_id: Mapped[int] = mapped_column(
        ForeignKey("farmers.id"),
        nullable=False
    )

    farmer: Mapped["Farmer"] = relationship(
        back_populates="farms"
    )

    crops: Mapped[list["Crop"]] = relationship(
        back_populates="farm",
        cascade="all, delete-orphan"
    )
