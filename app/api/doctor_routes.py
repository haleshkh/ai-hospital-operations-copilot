from fastapi import APIRouter

from app.schemas.doctor_schema import DoctorCreate
from app.database.db import SessionLocal
from app.database.models import Doctor

router = APIRouter()


@router.post("/doctor")
def create_doctor(doctor: DoctorCreate):

    db = SessionLocal()

    new_doctor = Doctor(
        name=doctor.name,
        specialization=doctor.specialization,
        phone=doctor.phone
    )

    db.add(new_doctor)
    db.commit()
    db.refresh(new_doctor)

    db.close()

    return {
        "message": "Doctor Added",
        "doctor_id": new_doctor.doctor_id
    }


@router.get("/doctors")
def get_doctors():

    db = SessionLocal()

    doctors = db.query(Doctor).all()

    db.close()

    return doctors