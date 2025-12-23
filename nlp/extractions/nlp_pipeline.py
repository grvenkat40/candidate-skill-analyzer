import spacy
import json

nlp = spacy.load("en_core_web_sm")

with open("C:/candidate-skill-analyzer/nlp/extractions/skills_patterns.json") as f:
    SKILLS = json.load(f)["skills"]
    # print(SKILLS)

def extract_skills(text):
    text = text.lower()
    doc = nlp(text)
    found_skill = set()

    for token in doc:
        if token.text in SKILLS:
            found_skill.add(token.text)

    for chunk in doc.noun_chunks:
        if chunk.text in SKILLS:
            found_skill.add(chunk.text)

    return list(found_skill)

# if __name__ == "__main__":
#     from resume_cleaner import extract_text_from_pdf, clean_text

#     resume_path = "C:/candidate-skill-analyzer/data/resume/Venkat G R-D.pdf"
#     raw_text = extract_text_from_pdf(resume_path)
#     cleaned_text = clean_text(raw_text)
#     # print(cleaned_text[:1000])
#     skills = extract_skills(cleaned_text)
#     print(skills)