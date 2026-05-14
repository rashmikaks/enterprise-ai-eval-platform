from sqlalchemy import Column, Integer, Float, String, ForeignKey

from app.db.database import Base


class Evaluation(Base):

    __tablename__ = "evaluations"

    id = Column(Integer, primary_key=True, index=True)

    agent_run_id = Column(Integer)

    accuracy_score = Column(Float)

    hallucination_score = Column(Float)

    tool_usage_score = Column(Float)

    comments = Column(String)