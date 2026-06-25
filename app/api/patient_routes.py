from fastapi import APIRouter

from app.schemas.patient_schema import PatientCreate
from app.database.db import SessionLocal
from app.database.models import Patient

router = APIRouter()


@router.post("/patient")
def create_patient(patient: PatientCreate):

    db = SessionLocal()

    new_patient = Patient(
        name=patient.name,
        age=patient.age,
        gender=patient.gender,
        phone=patient.phone
    )

    db.add(new_patient)
    db.commit()
    db.refresh(new_patient)

    db.close()

    return {
        "message": "Patient Added Successfully",
        "patient_id": new_patient.patient_id
    }


@router.get("/patients")
def get_patients():

    db = SessionLocal()

    patients = db.query(Patient).all()

    db.close()

    return patients