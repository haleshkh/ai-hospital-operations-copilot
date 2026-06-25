from sqlalchemy.orm import declarative_base
from sqlalchemy import Column, Integer, String

Base = declarative_base()


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String)
    password = Column(String)
    role = Column(String)


class Patient(Base):
    __tablename__ = "patients"

    patient_id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    age = Column(Integer)
    gender = Column(String)
    phone = Column(String)

class Appointment(Base):
    __tablename__ = "appointments"

    appointment_id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    patient_id = Column(Integer)

    doctor_name = Column(String)

    appointment_date = Column(String)    

class Doctor(Base):
    __tablename__ = "doctors"

    doctor_id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    name = Column(String)
    specialization = Column(String)
    phone = Column(String)