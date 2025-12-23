from sqlalchemy import Integer, String, Column
from sqlalchemy.dialects.postgresql import ARRAY
from backend.app.db.database import Base

class Job(Base):
    __tablename__ = "jobs"

    id = Column(Integer, primary_key=True)
    title = Column(String)
    company = Column(String)
    skills = Column(ARRAY(String))

