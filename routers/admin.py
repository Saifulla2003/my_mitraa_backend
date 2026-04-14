from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from database import get_db
from models.job import Job
from models.application import Application
from models.user import User
from schemas.job import JobCreate, JobUpdate, JobOut
from schemas.application import ApplicationOut, StatusUpdate
from dependencies import get_current_user

router = APIRouter(prefix="/admin", tags=["admin"])


# --- Admin guard ---
def require_admin(current_user: User = Depends(get_current_user)):
    if not getattr(current_user, "is_admin", False):
        raise HTTPException(status_code=403, detail="Admin access required")
    return current_user


# --- Job management ---

@router.post("/jobs", response_model=JobOut)
def create_job(
    data: JobCreate,
    db: Session = Depends(get_db),
    admin: User = Depends(require_admin),
):
    """Admin: create a new job posting."""
    job = Job(**data.model_dump())
    db.add(job)
    db.commit()
    db.refresh(job)
    return job


@router.get("/jobs", response_model=List[JobOut])
def list_all_jobs(
    db: Session = Depends(get_db),
    admin: User = Depends(require_admin),
):
    """Admin: list all jobs including inactive."""
    return db.query(Job).all()





@router.patch("/jobs/{job_id}", response_model=JobOut)
def partial_update_job(
    job_id: int,
    data: JobUpdate,
    db: Session = Depends(get_db),
    admin: User = Depends(require_admin),
):
    """Admin: partially update a job."""
    job = db.query(Job).filter(Job.id == job_id).first()
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(job, field, value)
    db.commit()
    db.refresh(job)
    return job


@router.delete("/jobs/{job_id}")
def delete_job(
    job_id: int,
    db: Session = Depends(get_db),
    admin: User = Depends(require_admin),
):
    """Admin: delete a job posting."""
    job = db.query(Job).filter(Job.id == job_id).first()
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    db.delete(job)
    db.commit()
    return {"detail": "Job deleted"}


# --- Application management ---

@router.get("/applications", response_model=List[ApplicationOut])
def list_applications(
    db: Session = Depends(get_db),
    admin: User = Depends(require_admin),
):
    """Admin: view all applications."""
    return db.query(Application).all()


@router.get("/applications/{application_id}", response_model=ApplicationOut)
def get_application(
    application_id: int,
    db: Session = Depends(get_db),
    admin: User = Depends(require_admin),
):
    """Admin: view a single application."""
    app = db.query(Application).filter(Application.id == application_id).first()
    if not app:
        raise HTTPException(status_code=404, detail="Application not found")
    return app


@router.patch("/applications/{application_id}/status", response_model=ApplicationOut)
def update_status(
    application_id: int,
    data: StatusUpdate,
    db: Session = Depends(get_db),
    admin: User = Depends(require_admin),
):
    """Admin: update application status."""
    app = db.query(Application).filter(Application.id == application_id).first()
    if not app:
        raise HTTPException(status_code=404, detail="Application not found")
    app.status = data.status
    db.commit()
    db.refresh(app)
    return app


@router.get("/jobs/{job_id}/applications", response_model=List[ApplicationOut])
def applications_by_job(
    job_id: int,
    db: Session = Depends(get_db),
    admin: User = Depends(require_admin),
):
    """Admin: all applications for a specific job."""
    job = db.query(Job).filter(Job.id == job_id).first()
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    return db.query(Application).filter(Application.job_id == job_id).all()
