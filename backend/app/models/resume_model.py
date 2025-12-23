from sqlalchemy import Column, Integer, String
from sqlalchemy.dialects.postgresql import ARRAY
from backend.app.db.database import Base

class Resume(Base):
    __tablename__ = 'resumes'

    id = Column(Integer, primary_key=True, index=True)
    filename = Column(String)
    skills = Column(ARRAY(String))
