import pdfplumber
import re

def extract_text_from_pdf(pdf_path):
    text = ""
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            text += page.extract_text() + "\n"
    return text

def clean_text(text):
    text = re.sub(r'\s+', '', text)
    text = text.replace("*", " ")
    return text.strip()

# if __name__ == "__main__":
#     resume_path = "C:/candidate-skill-analyzer/data/resume/Venkat G R-D.pdf"
#     raw_text = extract_text_from_pdf(resume_path)
#     cleaned_text = clean_text(raw_text)
#     print(cleaned_text[:1000])