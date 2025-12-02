import re
import docx
import PyPDF2

def parse_resume(file):
    """Extracts key info from resume (PDF/DOCX)."""
    text = ""

    if file.name.endswith(".pdf"):
        reader = PyPDF2.PdfReader(file)
        for page in reader.pages:
            text += page.extract_text()
    elif file.name.endswith(".docx"):
        doc = docx.Document(file)
        for para in doc.paragraphs:
            text += para.text + "\n"

    skills = re.findall(r"\b(Python|Django|AI|Machine Learning|SQL|Java|React)\b", text, re.I)
    experience = re.findall(r"\b\d+\s+years?\b", text, re.I)
    education = re.findall(r"(B\.?Tech|M\.?Tech|B\.?Sc|M\.?Sc|Ph\.?D)", text, re.I)

    return {"skills": ", ".join(skills), "experience": ", ".join(experience), "education": ", ".join(education)}
