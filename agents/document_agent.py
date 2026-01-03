from tools.document_tool import read_text
from tools.web_search_tool import web_search

STOPWORDS = {
    "what", "is", "the", "of", "who", "a", "an", "in", "to", "and", "for", "name"
}

def document_agent(question: str, document_path: str):
    document_text = read_text(document_path)
    question_lower = question.lower()
    lines = document_text.splitlines()

    keywords = [w for w in question_lower.split() if w not in STOPWORDS]
    

    # -------- EDUCATION / UNIVERSITY --------
    if any(word in question_lower for word in ["university", "college", "education"]):
        capture = False
        for line in lines:
            line_lower = line.lower()
            if "education" in line_lower:
                capture = True
                continue
            if capture and any(word in line_lower for word in ["university", "college"]):
                return "Answer from document: " + line.strip()
    # -------- NAME --------
    if "name" in question_lower:   
     for line in lines:
        if line.strip():   # first non-empty line
            return "Answer from document: " + line.strip()
    # -------- SKILLS --------
    if any(word in question_lower for word in ["skill", "technology", "programming", "languages"]):
        for line in lines:
            line_lower = line.lower()
            if any(word in line_lower for word in [
                "python", "java", "sql", "c++", "deep learning"
            ]):
                return "Answer from document: " + line.strip()

    # -------- PROJECTS --------
    if any(word in question_lower for word in ["project", "built", "developed"]):
        for line in lines:
            if "project" in line.lower():
                return "Answer from document: " + line.strip()

    # -------- EXPERIENCE / INTERNSHIP --------
    if any(word in question_lower for word in ["internship", "intern"]):
     for line in lines:
        if "intern" in line.lower():
            return "Answer from document: " + line.strip()


    # -------- CONTACT INFO --------
    if any(word in question_lower for word in ["email", "phone", "contact"]):
        for line in lines:
            if "@" in line or line.replace(" ", "").isdigit():
                return "Answer from document: " + line.strip()

    # -------- GENERIC DOCUMENT SEARCH --------
    for line in lines:
        match_count = sum(1 for word in keywords if word in line.lower())
        if match_count >= 2:
            return "Answer from document: " + line.strip()

    # -------- WEB FALLBACK --------
    return "Answer from web: " + web_search(question)
