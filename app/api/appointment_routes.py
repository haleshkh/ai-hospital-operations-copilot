from fastapi import APIRouter

from app.schemas.appointment_schema import AppointmentCreate
from app.database.db import SessionLocal
from app.database.models import Appointment

router = APIRouter()


@router.post("/appointment")
def create_appointment(appointment: AppointmentCreate):

    db = SessionLocal()

    new_appointment = Appointment(
        patient_id=appointment.patient_id,
        doctor_name=appointment.doctor_name,
        appointment_date=appointment.appointment_date
    )

    db.add(new_appointment)
    db.commit()
    db.refresh(new_appointment)

    db.close()

    return {
        "message": "Appointment Created",
        "appointment_id": new_appointment.appointment_id
    }


@router.get("/appointments")
def get_appointments():

    db = SessionLocal()

    appointments = db.query(Appointment).all()

    db.close()

    return appointments