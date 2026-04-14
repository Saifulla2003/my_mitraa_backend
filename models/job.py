from sqlalchemy import Column, Integer, String, Boolean, DateTime, Text
from sqlalchemy.sql import func
from database import Base

class Job(Base):
    __tablename__ = "jobs"

    id          = Column(Integer, primary_key=True, index=True)
    title       = Column(String(200), nullable=False)
    description = Column(Text, nullable=False)
    location    = Column(String(150), nullable=False)
    job_type    = Column(String(50), nullable=False)  # e.g. full-time, part-time, remote
    is_active   = Column(Boolean, default=True)
    created_at  = Column(DateTime, server_default=func.now())
