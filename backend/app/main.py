from app.api.v1.auth import router as auth_router
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.v1.crops import router as crop_router
from app.api.v1.farms import router as farm_router
from app.api.v1.farmers import router as farmer_router
from app.api.v1.dashboard import router as dashboard_router
app = FastAPI(
    title="AgriSmart API",
    description="Smart Agriculture Management System",
    version="1.0.0"
)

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

app.include_router(
    farmer_router,
    prefix="/api/v1"
)



app.include_router(farmer_router)
app.include_router(farm_router)
app.include_router(crop_router)
app.include_router(dashboard_router)
app.include_router(auth_router)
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
