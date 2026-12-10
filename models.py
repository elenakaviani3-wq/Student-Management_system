from sqlalchemy import String, Integer, Float
from sqlalchemy.orm import Mapped, mapped_column

from database import Base


class PersonModel(Base):

    __tablename__ = "persons"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    name: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    last_name: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    birth_year: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    height: Mapped[float] = mapped_column(
        Float,
        nullable=False
    )

    weight: Mapped[float] = mapped_column(
        Float,
        nullable=False
    )

    bmi: Mapped[float] = mapped_column(
        Float,
        nullable=False
    )