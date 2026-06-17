from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pathlib import Path

from routers import (
    auth_router,
    users_router,
    appointments_router,
    consultations_router,
    reports_router,
    chatbot_router,
    ai_results_router,
    medications_router,
    reminders_router
)

# Create FastAPI app
app = FastAPI(
    title="MedBridge API",
    description="Backend API for MedBridge Telemedicine Platform",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# CORS middleware (allow all origins for hosting)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Ensure upload directories exist
uploads_dir = Path("uploads")
(uploads_dir / "reports").mkdir(parents=True, exist_ok=True)
(uploads_dir / "prescriptions").mkdir(parents=True, exist_ok=True)

# Include routers
app.include_router(auth_router)
app.include_router(users_router)
app.include_router(appointments_router)
app.include_router(consultations_router)
app.include_router(reports_router)
app.include_router(chatbot_router)
app.include_router(ai_results_router)
app.include_router(medications_router)
app.include_router(reminders_router)


@app.get("/", tags=["Root"])
def root():
    """Root endpoint - API health check."""
    return {"message": "MedBridge API is running"}


@app.get("/health", tags=["Root"])
def health_check():
    """Health check endpoint."""
    return {
        "status": "healthy",
        "api": "MedBridge",
        "version": "1.0.0"
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="127.0.0.1",
        port=8000,
        reload=True
        )