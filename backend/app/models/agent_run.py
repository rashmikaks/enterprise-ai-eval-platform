from sqlalchemy import Column, Integer, String, Float, DateTime
from sqlalchemy.sql import func

from app.db.database import Base


class AgentRun(Base):

    __tablename__ = "agent_runs"

    id = Column(Integer, primary_key=True, index=True)

    task_id = Column(Integer)

    model_name = Column(String)

    status = Column(String)

    latency = Column(Float)

    token_usage = Column(Integer)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )