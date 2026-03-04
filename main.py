# main.py
from database import Base, engine, SessionLocal
from models import Patient, Doctor, Appointment
from datetime import datetime

# Drop the tables if they exist and create new ones (recreate from scratch for demo purposes)
Base.metadata.drop_all(bind=engine)


# Recreate the database tables
Base.metadata.create_all(bind=engine)
print("DB tables created successfully!")

# Open a session
session = SessionLocal()


# CRUD Operations

# Create a new patient
p1 = Patient(
    firstname="James",
    lastname="Degz",
    dob=datetime.strptime("2000-08-01", "%Y-%m-%d").date(),
    email="james.degz@gmail.com",
    mobile="1234567890"
)

# Add the patient to the session and commit the transaction
session.add(p1)
session.commit()

# Create a new doctor
d1 = Doctor(
    firstname="Dr. Lynn",
    lastname="Ramos",
    specialty="Cardiology",
    email="dr.lynn.ramos@gmail.com"
)

# Add the doctor to the session and commit the transaction
session.add(d1)
session.commit()

# Create a new appointment
a1 = Appointment(
    patient_id=p1.patient_id,
    doctor_id=d1.doctor_id,
    appointment_date=datetime.strptime("2026-03-15 10:00", "%Y-%m-%d %H:%M"),
    reason="Regular check-up"    
)

# Add the appointment to the session and commit the transaction
session.add(a1) 
session.commit()

print("Sample data added successfully!")


# Create a new query to retrieve all patients
patients = session.query(Patient).all()
print("Patients:")
for patient in patients:
    print(f"{patient.patient_id}: {patient.firstname} {patient.lastname}, DOB: {patient.dob}, Email: {patient.email}, Mobile: {patient.mobile}")

# Create a new query to retrieve all doctors
doctors = session.query(Doctor).all()
print("\nDoctors:")
for doctor in doctors:
    print(f"{doctor.doctor_id}: {doctor.firstname} {doctor.lastname}, Specialty: {doctor.specialty}, Email: {doctor.email}")

# Create a new query to retrieve all appointments
appointments = session.query(Appointment).all()
print("\nAppointments:")
for appointment in appointments:
    print(f"Appointment ID: {appointment.id}, Patient: {appointment.patient.firstname} {appointment.patient.lastname}, Doctor: {appointment.doctor.firstname} {appointment.doctor.lastname}, Date: {appointment.appointment_date}, Reason: {appointment.reason}")


# Insert a new patient and doctor, then create an appointment between them
p2 = Patient(
    firstname="Emily",
    lastname="Smith",
    dob=datetime.strptime("1995-05-20", "%Y-%m-%d").date(),
    email="emily.smith@gmail.com",
    mobile="0987654321"
)

# Add a new patient to the session and commit the transaction
session.add(p2)
session.commit()
print("New patient added successfully!")


# Update the patient's email
p2.email = "emilly.smith@gmail.com"
session.commit()
print("Patient email updated successfully!")

# Show all patients after adding the new patient
patients = session.query(Patient).all()
print("\nPatients after adding a new patient:")
for patient in patients:
    print(f"{patient.patient_id}: {patient.firstname} {patient.lastname}, DOB: {patient.dob}, Email: {patient.email}, Mobile: {patient.mobile}")




# Insert a new doctor
d2 = Doctor(
    firstname="Dr. Mark",
    lastname="Johnson",
    specialty="Dermatology",
    email="dr.mark.johnson@gmail.com"
)

# Add the doctor to the session and commit the transaction
session.add(d2)
session.commit()
print("New doctor added successfully!")

# Show all doctors after adding the new doctor
doctors = session.query(Doctor).all()
print("\nDoctors after adding a new doctor:")
for doctor in doctors:
    print(f"{doctor.doctor_id}: {doctor.firstname} {doctor.lastname}, Specialty: {doctor.specialty}, Email: {doctor.email}")


# Delete the second doctor
session.delete(d2)
session.commit()
print("Doctor deleted successfully!")

# Show all doctors after deleting the doctor    
doctors = session.query(Doctor).all()
print("\nDoctors after deleting a doctor:")
for doctor in doctors:
    print(f"{doctor.doctor_id}: {doctor.firstname} {doctor.lastname}, Specialty: {doctor.specialty}, Email: {doctor.email}")    

# Create a simple join query to retrieve all appointments along with patient and doctor information
appointment = session.query(Appointment).join(Patient).join(Doctor).all()
print("\nAppointments with Patient and Doctor Info:")
for appointment in appointments:
    print(f"Appointment ID: {appointment.id}, Patient: {appointment.patient.firstname} {appointment.patient.lastname}, Doctor: {appointment.doctor.firstname} {appointment.doctor.lastname}, Date: {appointment.appointment_date}, Reason: {appointment.reason}")

    
# Close the session
session.close()
