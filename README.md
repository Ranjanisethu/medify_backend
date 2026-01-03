# Agentic AI Backend

This project implements an Agentic AI workflow chatbot using FastAPI.

## Features
- Weather Intelligence Agent (OpenWeatherMap API)
- Document Understanding + Web Intelligence Agent
- Meeting Scheduling Agent with Weather Reasoning
- Natural Language to Database Queries
- Agentic reasoning to decide tools dynamically

## Agentic Flow
User Query  
→ Reasoning Agent  
→ Tool Selection (Weather / Document / Web / DB)  
→ Action Execution  
→ Final Response

## Tech Stack
- Python
- FastAPI
- OpenWeatherMap API
- SQL Database
- Swagger UI

## How to Run
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn app:app --reload
