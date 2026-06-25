from fastapi import FastAPI

from app.database.db import engine
from app.database.models import Base

from app.api.patient_routes import router as patient_router
from app.api.appointment_routes import router as appointment_router
from app.api.auth import router as auth_router
from app.api.doctor_routes import router as doctor_router
from app.api.rag_routes import router as rag_router
from app.api.chat_routes import router as chat_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="AI Hospital Operations Copilot"
)

app.include_router(patient_router)
app.include_router(appointment_router)
app.include_router(auth_router)
app.include_router(doctor_router)
app.include_router(rag_router)
app.include_router(chat_router)


@app.get("/")
def home():
    return {
        "message": "AI Hospital Copilot Running"
    }