from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import engine, Base
from routers import auth, jobs, admin

# Create all tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="MiTRAA API", version="1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(jobs.router)
app.include_router(admin.router)

@app.get("/")
def root():
    return {"message": "MiTRAA API is running"}