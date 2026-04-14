from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from database import get_db
from models.job import Job
from models.application import Application
from models.user import User
from schemas.job import JobOut
from schemas.application import ApplicationCreate, ApplicationOut
from dependencies import get_current_user

router = APIRouter(prefix="/jobs", tags=["jobs"])


@router.get("/", response_model=List[JobOut])
def list_jobs(db: Session = Depends(get_db)):
    """Public: list all active jobs."""
    return db.query(Job).filter(Job.is_active == True).all()


@router.get("/my/applications", response_model=List[ApplicationOut])
def my_applications(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Authenticated: candidate views their own applications."""
    return db.query(Application).filter(Application.user_id == current_user.id).all()


@router.get("/{job_id}", response_model=JobOut)
def get_job(job_id: int, db: Session = Depends(get_db)):
    """Public: get a single job by ID."""
    job = db.query(Job).filter(Job.id == job_id, Job.is_active == True).first()
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    return job


@router.post("/{job_id}/apply", response_model=ApplicationOut)
def apply_job(
    job_id: int,
    data: ApplicationCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),  # 401 if not signed in
):
    """
    Authenticated candidates only.
    Frontend redirects to /auth/login on 401.
    """
    job = db.query(Job).filter(Job.id == job_id, Job.is_active == True).first()
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")

    already = (
        db.query(Application)
        .filter(Application.user_id == current_user.id, Application.job_id == job_id)
        .first()
    )
    if already:
        raise HTTPException(status_code=400, detail="You have already applied for this job")

    application = Application(
        user_id=current_user.id,
        job_id=job_id,
        **data.model_dump()
    )
    db.add(application)
    db.commit()
    db.refresh(application)
    return application
