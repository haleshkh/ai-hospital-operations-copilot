from pydantic import BaseModel


class AppointmentCreate(BaseModel):
    patient_id: int
    doctor_name: str
    appointment_date: str