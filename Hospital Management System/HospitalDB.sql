Create Database HospitalDB;
Go
Use HospitalDB;
Go

CREATE TABLE Users (
    UserID INT PRIMARY KEY IDENTITY(1,1),
    Username NVARCHAR(50) NOT NULL UNIQUE,
    [Password] NVARCHAR(100) NOT NULL,
    [Role] NVARCHAR(20) NOT NULL CHECK ([Role] IN ('Admin', 'Receptionist'))
);
INSERT INTO Users (Username, [Password], [Role])
VALUES 
    ('admin', 'admin123', 'Admin'),
    ('reception', 'rec123', 'Receptionist');

CREATE TABLE Doctors (
	DoctorID INT PRIMARY KEY IDENTITY(1,1),
	FullName NVARCHAR(100) NOT NULL,
	ContactNo NVARCHAR(15) NOT NULL,
	[Address] NVARCHAR(200),
	Email NVARCHAR(100) UNIQUE NOT NULL,
	Gender NVARCHAR(10) CHECK (Gender IN ('Male','Female','Others')),
	Specialization NVARCHAR(100),
	Experience INT CHECK (Experience >= 0)
);

CREATE TABLE Patients (
    PatientID INT PRIMARY KEY IDENTITY(1,1),
    FullName NVARCHAR(100) NOT NULL,
    ContactNo NVARCHAR(15) NOT NULL,
    [Address] NVARCHAR(200),
    Email NVARCHAR(100) UNIQUE NOT NULL,
    Gender NVARCHAR(10) CHECK (Gender IN ('Male','Female','Others')),
    DateOfAdmission DATE NOT NULL
);

CREATE TABLE Appointments (
    AppointmentID INT PRIMARY KEY IDENTITY(1,1),
    PatientID INT NOT NULL,
    DoctorID INT NOT NULL,
    AppointmentDate DATE NOT NULL,
    AppointmentTime TIME NOT NULL,
    [Status] NVARCHAR(20) NOT NULL CHECK ([Status] IN ('Scheduled', 'Completed', 'Cancelled', 'Rescheduled')),
    FOREIGN KEY (PatientID) REFERENCES Patients(PatientID),
    FOREIGN KEY (DoctorID) REFERENCES Doctors(DoctorID)
);

CREATE TABLE Billing (
    BillingID INT PRIMARY KEY IDENTITY(1,1),
    AppointmentID INT NOT NULL,
    PatientID INT NOT NULL,
    DoctorID INT NOT NULL,
    BillingDate DATE NOT NULL,
    ConsultationFee DECIMAL(10, 2) NOT NULL,
    LabCharges DECIMAL(10, 2) NOT NULL,
    MedicalCharges DECIMAL(10, 2) NOT NULL,
    TotalAmount AS (ConsultationFee + LabCharges + MedicalCharges) PERSISTED,
    [Status] NVARCHAR(20) NOT NULL CHECK ([Status] IN ('Paid', 'Unpaid', 'Pending')),
    
    FOREIGN KEY (AppointmentID) REFERENCES Appointments(AppointmentID),
    FOREIGN KEY (PatientID) REFERENCES Patients(PatientID),
    FOREIGN KEY (DoctorID) REFERENCES Doctors(DoctorID)
);

select * from Doctors;
select * from Patients;
select * from Appointments;
select * from Billing;
select * from Rooms;
