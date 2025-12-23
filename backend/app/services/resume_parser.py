from nlp.extractions.resume_cleaner import extract_text_from_pdf, clean_text
from nlp.extractions.nlp_pipeline import extract_skills
from backend.app.db.database import SessionLocal
from backend.app.models.resume_model import Resume

def parse_resume(pdf_path: str):
    text = extract_text_from_pdf(pdf_path)
    cleaned = clean_text(text)
    skills = extract_skills(cleaned)
    return skills
    # return {
    #     "skills":skills
    # }

def save_resume(filename, skills):
    db = SessionLocal()
    resume = Resume(filename=filename, skills=skills)
    db.add(resume)
    db.commit()
    db.refresh(resume)
    db.close()

