from sqlalchemy import Column, Integer, String, Text

from app.database.db import Base


class AITool(Base):

    __tablename__ = "ai_tools"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String(255))

    category = Column(String(255))

    website = Column(String(255))

    pricing = Column(String(100))

    description = Column(Text)