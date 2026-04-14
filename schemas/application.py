from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from models.application import StatusEnum

class ApplicationCreate(BaseModel):
    full_name: str
    email:     str
    mobile:    str
    address:   Optional[str] = None
    city:      Optional[str] = None
    state:     Optional[str] = None
    country:   Optional[str] = None
    zip_code:  Optional[str] = None
    cv_url:    Optional[str] = None

class ApplicationOut(BaseModel):
    id:         int
    job_id:     int
    user_id:    int
    full_name:  str
    email:      str
    mobile:     str
    address:    Optional[str] = None
    city:       Optional[str] = None
    state:      Optional[str] = None
    country:    Optional[str] = None
    zip_code:   Optional[str] = None
    cv_url:     Optional[str] = None
    status:     StatusEnum
    applied_at: Optional[datetime] = None

    class Config:
        from_attributes = True

class StatusUpdate(BaseModel):
    status: StatusEnum
