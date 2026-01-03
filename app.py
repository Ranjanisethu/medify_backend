
from pydantic import BaseModel
from fastapi import FastAPI, UploadFile, File
from agents.reasoning_agent import reasoning_agent
import shutil
import os

class ChatRequest(BaseModel):
    query: str


app = FastAPI(
    title="Agentic AI Backend",
    description="Agentic AI workflow chatbot with weather, document, web, and DB agents",
    version="1.0"
)

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@app.post("/upload")
def upload_document(file: UploadFile = File(...)):
    global CURRENT_DOCUMENT_PATH

    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    CURRENT_DOCUMENT_PATH = file_path

    return {
        "message": "Document uploaded successfully",
        "filename": file.filename
    }

# -------------------------------
# CHAT ENDPOINT
# -------------------------------
@app.post("/chat")
def chat(request: ChatRequest):
    response = reasoning_agent(request.query, CURRENT_DOCUMENT_PATH)

    return {
        "question": request.query,
        "answer": response
    }

# -------------------------------
# DOCUMENT UPLOAD ENDPOINT
# -------------------------------
@app.post("/upload")
def upload_document(file: UploadFile = File(...)):
    global CURRENT_DOCUMENT_PATH

    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    CURRENT_DOCUMENT_PATH = file_path   # ⭐ important

    return {
        "message": "Document uploaded successfully",
        "filename": file.filename
    }



# -------------------------------
# HEALTH CHECK
# -------------------------------
@app.get("/")
def health_check():
    return {"status": "Agentic AI Backend is running"}
