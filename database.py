
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker


# اتصال به دیتابیس SQLite
engine = create_engine("sqlite:///bmi.db", echo=False)


# ساخت Base برای تعریف مدل‌ها
class Base(DeclarativeBase):
    pass


# ساخت Session Factory
SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    expire_on_commit=False
)


# ساخت جدول‌های دیتابیس
def create_database():
    import models

    Base.metadata.create_all(bind=engine)
