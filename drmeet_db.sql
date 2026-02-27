-- SQL script to create the drmeet_db database and its tables, along with sample data for Doctors, Patients, and Appointments.
CREATE DATABASE IF NOT EXISTS drmeet_db;
-- Switch to the newly created database
USE drmeet_db;

-- Create the Doctors table
CREATE TABLE Doctors (
	DoctorID INT AUTO_INCREMENT PRIMARY KEY,
    FirstName VARCHAR(50),
    LastName VARCHAR(50),
    Specialty VARCHAR(50),
    Email VARCHAR(100) NOT NULL UNIQUE
);
-- Create the Patients table
CREATE TABLE Patients (
	PatientID INT AUTO_INCREMENT PRIMARY KEY,
    FirstName VARCHAR(50),
    LastName VARCHAR(50),
    DateOfBirth DATE,
    Email VARCHAR(100) NOT NULL UNIQUE,
    PhoneNumber VARCHAR(20)
);
-- Create the Appointments table with foreign keys referencing Doctors and Patients
CREATE TABLE Appointments (
	AppointmentID INT AUTO_INCREMENT PRIMARY KEY,
    PatientID INT,
    DoctorID INT,
    AppointmentDateTime DATETIME,
    Reason VARCHAR(255),
    FOREIGN KEY (PatientID) REFERENCES Patients(PatientID),
    FOREIGN KEY (DoctorID) REFERENCES Doctors(DoctorID)
);

-- Insert sample data into the Doctors table
INSERT INTO Doctors (FirstName, LastName, Specialty, Email)
VALUES ('James Phillip', 'De Guzman', 'Cardiology', 'jamesdeguzman@gmail.com');

-- Insert sample data into the Patients table
INSERT INTO Patients (FirstName, LastName, DateOfBirth, Email, PhoneNumber)
VALUES ('Marie', 'Digby', '1991-03-06', 'mariedigby@gmail.com', '555-1234');

-- Insert sample data into the Appointments table
INSERT INTO Appointments (PatientID, DoctorID, AppointmentDateTime, Reason)
VALUES (1, 1, '2026-02-23 09:00:00', 'Regular checkup');