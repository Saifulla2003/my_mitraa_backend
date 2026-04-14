from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Enum, Text
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from database import Base
import enum

class StatusEnum(str, enum.Enum):
    applied   = "applied"
    reviewed  = "reviewed"
    rejected  = "rejected"
    accepted  = "accepted"

class Application(Base):
    __tablename__ = "applications"

    id         = Column(Integer, primary_key=True, index=True)
    user_id    = Column(Integer, ForeignKey("users.id"), nullable=False)
    job_id     = Column(Integer, ForeignKey("jobs.id"), nullable=False)

    # Form fields
    full_name  = Column(String, nullable=False)
    email      = Column(String, nullable=False)
    mobile     = Column(String, nullable=False)
    address    = Column(String, nullable=True)
    city       = Column(String, nullable=True)
    state      = Column(String, nullable=True)
    country    = Column(String, nullable=True)
    zip_code   = Column(String, nullable=True)
    cv_url     = Column(String, nullable=True)  # Cloudinary URL

    status     = Column(Enum(StatusEnum), default=StatusEnum.applied)
    applied_at = Column(DateTime, server_default=func.now())

    user = relationship("User")
    job  = relationship("Job")