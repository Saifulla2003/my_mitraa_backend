from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class JobCreate(BaseModel):
    title:       str
    description: str
    location:    str
    job_type:    str
    is_active:   bool = True

class JobUpdate(BaseModel):
    title:       Optional[str] = None
    description: Optional[str] = None
    location:    Optional[str] = None
    job_type:    Optional[str] = None
    is_active:   Optional[bool] = None

class JobOut(BaseModel):
    id:          int
    title:       str
    description: str
    location:    str
    job_type:    str
    is_active:   bool
    created_at:  Optional[datetime] = None

    class Config:
        from_attributes = True
