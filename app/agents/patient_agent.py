from app.database.db import SessionLocal
from app.database.models import Patient


def get_all_patients():

    db = SessionLocal()

    patients = db.query(Patient).all()

    db.close()

    return patients