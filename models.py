# Import SQLAlchemy column data types
from sqlalchemy import String, Integer, Float

# Import tools for defining typed ORM columns
from sqlalchemy.orm import Mapped, mapped_column

# Import the Base class used to define database models
from database import Base


# Define the PersonModel class as a database model
class PersonModel(Base):

    # Set the database table name
    __tablename__ = "persons"

    # Define the primary key for each person
    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,       # Uniquely identifies each record
        autoincrement=True      # Automatically generates the ID
    )

    # Store the person's first name
    name: Mapped[str] = mapped_column(
        String(100),
        nullable=False          # This field cannot be empty (NULL)
    )

    # Store the person's last name
    last_name: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    # Store the person's birth year
    birth_year: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    # Store the person's height in centimeters
    height: Mapped[float] = mapped_column(
        Float,
        nullable=False
    )

    # Store the person's weight in kilograms
    weight: Mapped[float] = mapped_column(
        Float,
        nullable=False
    )

    # Store the calculated Body Mass Index (BMI)
    bmi: Mapped[float] = mapped_column(
        Float,
        nullable=False
    )