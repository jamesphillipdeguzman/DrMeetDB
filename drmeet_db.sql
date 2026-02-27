CREATE DATABASE IF NOT EXISTS drmeet_db;
USE drmeet_db;

CREATE TABLE Doctors (
	DoctorID INT AUTO_INCREMENT PRIMARY KEY,
    FirstName VARCHAR(50),
    LastName VARCHAR(50),
    Specialty VARCHAR(50),
    Email VARCHAR(100) NOT NULL UNIQUE
);

CREATE TABLE Patients (
	PatientID INT AUTO_INCREMENT PRIMARY KEY,
    FirstName VARCHAR(50),
    LastName VARCHAR(50),
    DateOfBirth DATE,
    Email VARCHAR(100) NOT NULL UNIQUE,
    PhoneNumber VARCHAR(20)
);

CREATE TABLE Appointments (
	AppointmentID INT AUTO_INCREMENT PRIMARY KEY,
    PatientID INT,
    DoctorID INT,
    AppointmentDateTime DATETIME,
    Reason VARCHAR(255),
    FOREIGN KEY (PatientID) REFERENCES Patients(PatientID),
    FOREIGN KEY (DoctorID) REFERENCES Doctors(DoctorID)
);

INSERT INTO Doctors (FirstName, LastName, Specialty, Email)
VALUES ('James Phillip', 'De Guzman', 'Cardiology', 'jamesdeguzman@gmail.com');

INSERT INTO Patients (FirstName, LastName, DateOfBirth, Email, PhoneNumber)
VALUES ('Marie', 'Digby', '1991-03-06', 'mariedigby@gmail.com', '555-1234');

INSERT INTO Appointments (PatientID, DoctorID, AppointmentDateTime, Reason)
VALUES (1, 1, '2026-02-23 09:00:00', 'Regular checkup');