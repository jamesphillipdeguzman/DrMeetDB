import mysql.connector
from dotenv import load_dotenv
import os

# Load my env file
load_dotenv()

# Read from my env file
DB_NAME = os.environ.get("DB_NAME_TEST")
DB_HOST = os.environ.get("DB_HOST_TEST")
DB_USER = os.environ.get("DB_USER_TEST")
DB_PORT = int(os.environ.get("DB_PORT_TEST")) # Convert the port to an integer
DB_PASSWORD = os.environ.get("DB_PASSWORD_TEST")

# Connect to my local database using the credentials from my env file
conn = mysql.connector.connect(
    host=DB_HOST,
    user=DB_USER,
    password=DB_PASSWORD,
    database=DB_NAME,
    port=DB_PORT
)

# Create a cursor object to interact with the database
cursor =conn.cursor()


try: 
  

# CRUD Operations goes here...

    # --- CREATE ---


    # Inser a new patient into the Patients table
    insert_new_patient = """
        INSERT INTO Patients (FirstName, LastName, DateOfBirth, Email, PhoneNumber)
        VALUES (%s, %s, %s, %s, %s) 
    """

    # Data for the new patient to be inserted
    patient_data = ('Jarom', 'Degz', '1982-04-15', 'jarom@gmail.com', '555-1234')

    # Insert a new patient into the Patients table
    cursor.execute(insert_new_patient, patient_data)
    conn.commit() # Save the transaction and commit the changes to the database

    # Insert a new doctor into the Doctors table
    insert_new_doctor = """
        INSERT INTO Doctors (FirstName, LastName, Specialty, Email)
        VALUES (%s, %s, %s, %s) 
    
    """
    # Data for the new doctor to be inserted
    doctor_data = ('Angela', 'Cabintoy', 'Dermatology', 'angela.cabintoy@gmail.com') 

    # Insert a new doctor into the Doctors table
    cursor.execute(insert_new_doctor, doctor_data)
    conn.commit() # Save the transaction and commit the changes to the database


    # Insert a new appointment into the Appointments table
    insert_new_appointment = """ 
        INSERT INTO Appointments (PatientID, DoctorID, AppointmentDateTime, Reason)
        VALUES (%s, %s, %s, %s)
    """
    # Data for the new appointment to be inserted
    appointment_data = (1, 1, '2026-02-25 14:00:00', 'Skin rash consultation')
    # Insert a new appointment into the Appointments table
    cursor.execute(insert_new_appointment, appointment_data)
    conn.commit() # Save the transaction and commit the changes to the database

    # --- READ ---
    # Retrieve all doctors from the Doctors table
    select_all_doctors = "SELECT * FROM Doctors"

    # Execute the SQL command to select all doctors
    cursor.execute(select_all_doctors)
    print("Doctors in the database:")
    # Return the rows from the executed command
    doctors = cursor.fetchall()
    # Select all doctors and print their details
    for doctor in doctors:
        print(doctor)

    # Retrieve all patients from the Patients table
    select_all_patients = "SELECT * FROM Patients" 

    # Execute the SQL command to select all patients
    cursor.execute(select_all_patients) 
    print("\nPatients in the database:")
    # Return the rows from the executed command
    patients = cursor.fetchall()
    # Select all patients and print their details   
    for patient in patients:
        print(patient)

    # Retrieve all appointments from the Appointments table
    select_all_appointments = "SELECT * FROM Appointments"
    # Execute the SQL command to select all appointments
    cursor.execute(select_all_appointments)
    print("\nAppointments in the database:")
    # Return the rows from the executed command
    appointments = cursor.fetchall()
    # Select all appointments and print their details
    for appointment in appointments:
        print(appointment)

    # Create a SQL query to retrieve all appointments along with the corresponding doctor and patient names
    select_appointments_with_details = """
        SELECT a.AppointmentID, p.FirstName AS PatientFirstName, p.LastName AS PatientLastName,
        d.FirstName AS DoctorFirstName, d.LastName AS DoctorLastName, a.AppointmentDateTime, a.Reason
        FROM Appointments a
        JOIN Patients p ON a.PatientID = p.PatientID
        JOIN Doctors d ON a.DoctorID = d.DoctorID
        ORDER BY a.AppointmentDateTime   
 """
    # Execute the SQL command to select appointments with details
    cursor.execute(select_appointments_with_details)
    
    print("\nAppointments with details:")
    # Return the rows from the executed command
    appointments_with_details = cursor.fetchall()
    # Select all appointments with details and print their details
    for appointment in appointments_with_details:
        print(appointment)

    # -- UPDATE ---
    # Update the specialty of a doctor based on their email
    update_doctor_specialty = """
        UPDATE Doctors
        SET specialty = %s
        WHERE email = %s
    """

    update_specialty_data = ('Pediatrics', 'angela.cabintoy@gmail.com')

    # Execute the SQL command to update the doctor's specialty
    cursor.execute(update_doctor_specialty, update_specialty_data)
    conn.commit() # Save the transaction and commit the changes to the database

    # Fetch all the doctors to verify the update
    cursor.execute(select_all_doctors)
    print("\nAfter updating specialty:")
    doctors = cursor.fetchall()
    # Select all doctors and print their details
    for doctor in doctors:
        print(doctor)

  
    # --- DELETE ---
    # Delete an appointment based on its ID
    
    delete_appointment = """ 
        DELETE FROM Appointments
        WHERE AppointmentID = %s
    """

    delete_appointment_data = (1,) # Tuple with a single value, hence the comma

    # Execute the SQL command to delete the doctor
    cursor.execute(delete_appointment, delete_appointment_data)
    conn.commit() # Save the transaction and commit the changes to the database

    print("\nAfter deleting the appointment:")
    cursor.execute(select_all_appointments)
    appointments = cursor.fetchall()
    # Select all appointments and print their details
    for appointment in appointments:
        print(appointment)


finally:
    # Clean up by closing the cursor and connection
    cursor.close()
    conn.close()
