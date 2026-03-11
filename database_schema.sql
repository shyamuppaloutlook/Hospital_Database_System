-- Hospital Management System Database Schema
-- MySQL Database with optimized indexing for high-speed retrieval

CREATE DATABASE IF NOT EXISTS hospital_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE hospital_db;

-- Patients Table
CREATE TABLE patients (
    id INT AUTO_INCREMENT PRIMARY KEY,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    date_of_birth DATE NOT NULL,
    email VARCHAR(120) UNIQUE NOT NULL,
    phone VARCHAR(20) NOT NULL,
    address TEXT,
    emergency_contact VARCHAR(100),
    blood_type VARCHAR(5),
    allergies TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    
    INDEX idx_patient_name (last_name, first_name),
    INDEX idx_patient_email (email),
    INDEX idx_patient_phone (phone),
    INDEX idx_patient_dob (date_of_birth),
    INDEX idx_patient_created (created_at)
);

-- Doctors Table
CREATE TABLE doctors (
    id INT AUTO_INCREMENT PRIMARY KEY,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    specialization VARCHAR(100) NOT NULL,
    email VARCHAR(120) UNIQUE NOT NULL,
    phone VARCHAR(20) NOT NULL,
    license_number VARCHAR(50) UNIQUE,
    years_experience INT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    
    INDEX idx_doctor_name (last_name, first_name),
    INDEX idx_doctor_specialization (specialization),
    INDEX idx_doctor_email (email),
    INDEX idx_doctor_license (license_number)
);

-- Appointments Table
CREATE TABLE appointments (
    id INT AUTO_INCREMENT PRIMARY KEY,
    patient_id INT NOT NULL,
    doctor_id INT NOT NULL,
    appointment_date DATETIME NOT NULL,
    duration INT DEFAULT 30 COMMENT 'Duration in minutes',
    status ENUM('scheduled', 'completed', 'cancelled', 'no_show') DEFAULT 'scheduled',
    notes TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    
    FOREIGN KEY (patient_id) REFERENCES patients(id) ON DELETE CASCADE,
    FOREIGN KEY (doctor_id) REFERENCES doctors(id) ON DELETE CASCADE,
    
    INDEX idx_appointment_date (appointment_date),
    INDEX idx_appointment_patient (patient_id),
    INDEX idx_appointment_doctor (doctor_id),
    INDEX idx_appointment_status (status),
    INDEX idx_appointment_doctor_date (doctor_id, appointment_date),
    INDEX idx_appointment_patient_date (patient_id, appointment_date)
);

-- Medical Records Table
CREATE TABLE medical_records (
    id INT AUTO_INCREMENT PRIMARY KEY,
    patient_id INT NOT NULL,
    doctor_id INT NOT NULL,
    visit_date DATETIME DEFAULT CURRENT_TIMESTAMP,
    diagnosis TEXT NOT NULL,
    treatment TEXT,
    prescription TEXT,
    notes TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    
    FOREIGN KEY (patient_id) REFERENCES patients(id) ON DELETE CASCADE,
    FOREIGN KEY (doctor_id) REFERENCES doctors(id) ON DELETE CASCADE,
    
    INDEX idx_medical_patient (patient_id),
    INDEX idx_medical_doctor (doctor_id),
    INDEX idx_medical_date (visit_date),
    INDEX idx_medical_patient_date (patient_id, visit_date)
);

-- Administrative Requests Table
CREATE TABLE admin_requests (
    id INT AUTO_INCREMENT PRIMARY KEY,
    request_type ENUM('booking_change', 'record_access', 'insurance_claim', 'referral', 'prescription_renewal', 'other') NOT NULL,
    status ENUM('pending', 'approved', 'rejected', 'processing') DEFAULT 'pending',
    patient_id INT,
    details TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    processed_at TIMESTAMP NULL,
    processed_by INT,
    
    FOREIGN KEY (patient_id) REFERENCES patients(id) ON DELETE SET NULL,
    FOREIGN KEY (processed_by) REFERENCES doctors(id) ON DELETE SET NULL,
    
    INDEX idx_admin_status (status),
    INDEX idx_admin_type (request_type),
    INDEX idx_admin_patient (patient_id),
    INDEX idx_admin_created (created_at),
    INDEX idx_admin_processor (processed_by)
);

-- Specializations Table for Doctor Categories
CREATE TABLE specializations (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) UNIQUE NOT NULL,
    description TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Departments Table
CREATE TABLE departments (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    description TEXT,
    head_doctor_id INT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    
    FOREIGN KEY (head_doctor_id) REFERENCES doctors(id) ON DELETE SET NULL,
    INDEX idx_department_name (name)
);

-- Insert sample data for testing
INSERT INTO specializations (name, description) VALUES
('Cardiology', 'Heart and cardiovascular system'),
('Neurology', 'Brain and nervous system'),
('Pediatrics', 'Children healthcare'),
('Orthopedics', 'Bones and joints'),
('General Practice', 'Primary healthcare'),
('Emergency Medicine', 'Emergency care'),
('Dermatology', 'Skin conditions'),
('Psychiatry', 'Mental health');

INSERT INTO departments (name, description) VALUES
('Emergency', 'Emergency medical care'),
('Outpatient', 'Outpatient services'),
('Inpatient', 'Inpatient care'),
('Diagnostic', 'Diagnostic services'),
('Surgery', 'Surgical services'),
('Pharmacy', 'Medication dispensing');

-- Insert sample doctors
INSERT INTO doctors (first_name, last_name, specialization, email, phone, license_number, years_experience) VALUES
('John', 'Smith', 'Cardiology', 'john.smith@hospital.com', '5551234567', 'MD12345', 15),
('Sarah', 'Johnson', 'Neurology', 'sarah.johnson@hospital.com', '5552345678', 'MD67890', 12),
('Michael', 'Brown', 'Pediatrics', 'michael.brown@hospital.com', '5553456789', 'MD11111', 8),
('Emily', 'Davis', 'General Practice', 'emily.davis@hospital.com', '5554567890', 'MD22222', 10),
('David', 'Wilson', 'Orthopedics', 'david.wilson@hospital.com', '5555678901', 'MD33333', 20);

-- Insert sample patients
INSERT INTO patients (first_name, last_name, date_of_birth, email, phone, address, emergency_contact, blood_type, allergies) VALUES
('Alice', 'Johnson', '1985-06-15', 'alice.j@email.com', '5551234567', '123 Main St, City', 'Bob Johnson 5559876543', 'A+', 'Penicillin'),
('Bob', 'Smith', '1990-03-22', 'bob.smith@email.com', '5552345678', '456 Oak Ave, Town', 'Mary Smith 5558765432', 'O+', 'None'),
('Carol', 'Williams', '1978-11-08', 'carol.w@email.com', '5553456789', '789 Pine Rd, Village', 'Tom Williams 5557654321', 'B-', 'Peanuts'),
('David', 'Brown', '1995-02-14', 'david.brown@email.com', '5554567890', '321 Elm St, County', 'Lisa Brown 5556543210', 'AB+', 'Latex'),
('Eva', 'Martinez', '1982-07-30', 'eva.m@email.com', '5555678901', '654 Maple Dr, State', 'Carlos Martinez 5555432109', 'O-', 'Shellfish');

-- Insert sample appointments
INSERT INTO appointments (patient_id, doctor_id, appointment_date, duration, status, notes) VALUES
(1, 1, '2024-01-15 09:00:00', 30, 'completed', 'Regular checkup'),
(2, 2, '2024-01-15 10:30:00', 45, 'completed', 'Follow-up consultation'),
(3, 3, '2024-01-15 14:00:00', 30, 'scheduled', 'Initial visit'),
(4, 4, '2024-01-16 11:00:00', 30, 'scheduled', 'Annual physical'),
(5, 5, '2024-01-16 15:30:00', 60, 'scheduled', 'Knee pain consultation');

-- Insert sample medical records
INSERT INTO medical_records (patient_id, doctor_id, visit_date, diagnosis, treatment, prescription, notes) VALUES
(1, 1, '2024-01-15 09:00:00', 'Hypertension', 'Lifestyle changes, medication', 'Lisinopril 10mg daily', 'Patient advised to reduce sodium intake'),
(2, 2, '2024-01-15 10:30:00', 'Migraine', 'Pain management, preventive medication', 'Sumatriptan as needed', 'Trigger identification recommended'),
(3, 3, '2024-01-15 14:00:00', 'Common cold', 'Symptomatic treatment', 'Acetaminophen as needed', 'Rest and fluids advised');

-- Insert sample admin requests
INSERT INTO admin_requests (request_type, status, patient_id, details) VALUES
('booking_change', 'pending', 1, 'Patient requests to change appointment from Jan 20 to Jan 22 due to work conflict'),
('record_access', 'approved', 2, 'Patient requests access to previous medical records from 2022'),
('insurance_claim', 'processing', 3, 'Submit insurance claim for recent visit'),
('referral', 'pending', 4, 'Request referral to specialist for chronic back pain'),
('prescription_renewal', 'approved', 5, 'Renew prescription for chronic medication');

-- Create views for common queries
CREATE VIEW patient_summary AS
SELECT 
    p.id,
    CONCAT(p.first_name, ' ', p.last_name) AS full_name,
    p.email,
    p.phone,
    p.blood_type,
    p.date_of_birth,
    TIMESTAMPDIFF(YEAR, p.date_of_birth, CURDATE()) AS age,
    COUNT(a.id) AS appointment_count,
    MAX(a.appointment_date) AS last_appointment
FROM patients p
LEFT JOIN appointments a ON p.id = a.patient_id
GROUP BY p.id;

CREATE VIEW doctor_summary AS
SELECT 
    d.id,
    CONCAT(d.first_name, ' ', d.last_name) AS full_name,
    d.specialization,
    d.email,
    d.phone,
    d.years_experience,
    COUNT(a.id) AS appointment_count,
    COUNT(DISTINCT a.patient_id) AS patient_count,
    AVG(TIMESTAMPDIFF(YEAR, p.date_of_birth, CURDATE())) AS avg_patient_age
FROM doctors d
LEFT JOIN appointments a ON d.id = a.doctor_id
LEFT JOIN patients p ON a.patient_id = p.id
GROUP BY d.id;

CREATE VIEW appointment_statistics AS
SELECT 
    DATE(appointment_date) AS date,
    COUNT(*) AS total_appointments,
    COUNT(CASE WHEN status = 'completed' THEN 1 END) AS completed,
    COUNT(CASE WHEN status = 'cancelled' THEN 1 END) AS cancelled,
    COUNT(CASE WHEN status = 'scheduled' THEN 1 END) AS scheduled
FROM appointments
GROUP BY DATE(appointment_date)
ORDER BY date DESC;

-- Create stored procedures for common operations
DELIMITER //

CREATE PROCEDURE GetPatientAppointments(IN patient_id_param INT)
BEGIN
    SELECT 
        a.id,
        a.appointment_date,
        a.duration,
        a.status,
        CONCAT(d.first_name, ' ', d.last_name) AS doctor_name,
        d.specialization,
        a.notes
    FROM appointments a
    JOIN doctors d ON a.doctor_id = d.id
    WHERE a.patient_id = patient_id_param
    ORDER BY a.appointment_date DESC;
END //

CREATE PROCEDURE GetDoctorSchedule(IN doctor_id_param INT, IN date_param DATE)
BEGIN
    SELECT 
        a.id,
        a.appointment_date,
        a.duration,
        a.status,
        CONCAT(p.first_name, ' ', p.last_name) AS patient_name,
        p.phone,
        a.notes
    FROM appointments a
    JOIN patients p ON a.patient_id = p.id
    WHERE a.doctor_id = doctor_id_param 
    AND DATE(a.appointment_date) = date_param
    ORDER BY a.appointment_date;
END //

CREATE PROCEDURE UpdateAppointmentStatus(IN appointment_id_param INT, IN new_status VARCHAR(20))
BEGIN
    UPDATE appointments 
    SET status = new_status, updated_at = CURRENT_TIMESTAMP
    WHERE id = appointment_id_param;
    
    SELECT ROW_COUNT() AS rows_affected;
END //

DELIMITER ;

-- Create triggers for data integrity
DELIMITER //

CREATE TRIGGER before_patient_insert 
BEFORE INSERT ON patients
FOR EACH ROW
BEGIN
    -- Ensure email is lowercase
    SET NEW.email = LOWER(NEW.email);
    
    -- Clean phone number (remove dashes and spaces)
    SET NEW.phone = REPLACE(REPLACE(NEW.phone, '-', ''), ' ', '');
END //

CREATE TRIGGER before_appointment_insert 
BEFORE INSERT ON appointments
FOR EACH ROW
BEGIN
    -- Prevent double booking for same doctor at same time
    DECLARE conflict_count INT;
    
    SELECT COUNT(*) INTO conflict_count
    FROM appointments
    WHERE doctor_id = NEW.doctor_id
    AND appointment_date = NEW.appointment_date
    AND status IN ('scheduled', 'completed');
    
    IF conflict_count > 0 THEN
        SIGNAL SQLSTATE '45000' 
        SET MESSAGE_TEXT = 'Doctor already has an appointment at this time';
    END IF;
END //

DELIMITER ;

-- Performance optimization settings
-- Set up proper indexing for high-speed queries
-- These indexes support the 20% latency reduction goal

-- Composite index for patient search
CREATE INDEX idx_patient_search ON patients(last_name, first_name, email);

-- Composite index for appointment scheduling
CREATE INDEX idx_appointment_schedule ON appointments(doctor_id, appointment_date, status);

-- Composite index for medical record lookup
CREATE INDEX idx_medical_lookup ON medical_records(patient_id, visit_date DESC);

-- Full-text search for diagnosis (if needed)
-- ALTER TABLE medical_records ADD FULLTEXT(diagnosis, treatment);

-- Set up query cache optimization
-- SET GLOBAL query_cache_size = 268435456; -- 256MB
-- SET GLOBAL query_cache_type = ON;

-- Create summary tables for analytics
CREATE TABLE daily_statistics (
    date DATE PRIMARY KEY,
    new_patients INT DEFAULT 0,
    total_appointments INT DEFAULT 0,
    completed_appointments INT DEFAULT 0,
    cancelled_appointments INT DEFAULT 0,
    revenue DECIMAL(10,2) DEFAULT 0.00,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Store this schema for reference
SELECT 'Hospital Management System Database Schema Created Successfully' AS status;
