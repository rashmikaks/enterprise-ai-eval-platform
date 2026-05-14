from sqlalchemy import Column, Integer, String, Text, ForeignKey
from app.db.database import Base


class Ticket(Base):
    __tablename__ = "tickets"

    id = Column(Integer, primary_key=True, index=True)

    customer_id = Column(Integer, ForeignKey("customers.id"))

    issue_type = Column(String)

    description = Column(Text)

    status = Column(String, default="open")