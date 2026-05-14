from sqlalchemy import Column, Integer, String
from app.db.database import Base


class Inventory(Base):
    __tablename__ = "inventory"

    id = Column(Integer, primary_key=True, index=True)

    product_name = Column(String)

    stock = Column(Integer)

    warehouse_location = Column(String)