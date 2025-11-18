CREATE TABLE PatientMedicalRecords (
    PatientID INT PRIMARY KEY AUTO_INCREMENT,
    Name VARCHAR(100) NOT NULL,
    Age INT,
    Gender VARCHAR(20),
    BloodType VARCHAR(5),
    MedicalCondition VARCHAR(255),
    DateOfAdmission DATE,
    Doctor VARCHAR(100),
    Hospital VARCHAR(150),
    InsuranceProvider VARCHAR(150),
    BillingAmount DECIMAL(10,2),
    RoomNumber VARCHAR(20),
    AdmissionType VARCHAR(50),
    DischargeDate DATE,
    Medication VARCHAR(255),
    TestResults TEXT
);

CREATE INDEX idx_patient_name ON PatientMedicalRecords(Name);