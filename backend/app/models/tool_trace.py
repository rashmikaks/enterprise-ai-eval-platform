from sqlalchemy import Column, Integer, String, Text

from app.db.database import Base


class ToolTrace(Base):

    __tablename__ = "tool_traces"

    id = Column(Integer, primary_key=True, index=True)

    tool_name = Column(String)

    tool_input = Column(Text)

    tool_output = Column(Text)

    execution_status = Column(String)