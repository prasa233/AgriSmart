
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="AgriSmart API",
    description="Smart Agriculture Management System",
    version="1.0.0"
)

# React frontend connection
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {
        "message": "Welcome to AgriSmart API",
        "project": "Smart Agriculture Management System",
        "status": "Running"
    }

@app.get("/api/v1/health")
def health_check():
    return {
        "status": "healthy",
        "application": "AgriSmart",
        "version": "1.0.0"
    }
