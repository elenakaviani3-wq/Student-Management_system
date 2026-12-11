# Import create_engine to establish a database connection
from sqlalchemy import create_engine

# Import DeclarativeBase for defining ORM models
# Import sessionmaker to create database sessions
from sqlalchemy.orm import DeclarativeBase, sessionmaker


# Create a connection to the SQLite database
engine = create_engine("sqlite:///bmi.db", echo=False)


# Define the base class for all database models
class Base(DeclarativeBase):
    pass


# Create a session factory for managing database operations
SessionLocal = sessionmaker(
    bind=engine,                 # Connect sessions to the database engine
    autoflush=False,             # Disable automatic flushing before queries
    expire_on_commit=False       # Keep object attributes accessible after commit
)


# Create all database tables based on the defined models
def create_database():

    # Import models to register their tables in Base.metadata
    import models

    # Create tables that do not already exist in the database
    Base.metadata.create_all(bind=engine)