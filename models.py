# models.py
from sqlalchemy import Column, Integer, String, DateTime, Date, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class Patient(Base):
    __tablename__ = "patients" # Patient table
    patient_id = Column(Integer, primary_key=True, autoincrement=True)
    firstname = Column(String(50), nullable=False)
    lastname = Column(String(50), nullable=False)
    dob = Column(Date)
    email = Column(String(100), unique=True)
    mobile = Column(String(11), unique=True)

    appointments = relationship("Appointment", back_populates="patient")

class Doctor(Base):
    __tablename__ = "doctors" # Doctor table
    doctor_id = Column(Integer, primary_key=True, autoincrement=True)
    firstname = Column(String(50), nullable=False)
    lastname = Column(String(50), nullable=False)
    specialty = Column(String(100), nullable=False)
    email = Column(String(100), unique=True)

    appointments = relationship("Appointment", back_populates="doctor")
    

class Appointment(Base):
    __tablename__ = "appointments" # Appointment table
    id = Column(Integer, primary_key=True, autoincrement=True)
    patient_id = Column(Integer, ForeignKey("patients.patient_id"),nullable=False)
    doctor_id = Column(Integer, ForeignKey("doctors.doctor_id"),nullable=False)
    appointment_date = Column(DateTime, nullable=False)
    reason = Column(String(255))

    # Create a relationship to the Patient and Doctor tables
    patient = relationship("Patient", back_populates="appointments")
    doctor = relationship("Doctor", back_populates="appointments")
