from app.database.db import SessionLocal
from app.database.models import Doctor


def get_all_doctors():

    db = SessionLocal()

    doctors = db.query(Doctor).all()

    db.close()

    return doctors