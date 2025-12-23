from fastapi import FastAPI
from backend.app.api.routes import resume
from backend.app.db.database import engine, Base
from backend.app.models import resume_model

app = FastAPI(title="Candidate Skill Analyzer")

app.include_router(resume.router)
Base.metadata.create_all(bind=engine)
