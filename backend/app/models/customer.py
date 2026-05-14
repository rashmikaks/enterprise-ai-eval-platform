from sqlalchemy import Column, Integer, String, Float
from app.db.database import Base


class Customer(Base):
    __tablename__ = "customers"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String, nullable=False)

    email = Column(String, unique=True)

    account_status = Column(String, default="active")

    total_spent = Column(Float, default=0)