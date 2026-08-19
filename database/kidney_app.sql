-- =====================================================
-- AI BASED KIDNEY CANCER DETECTION SYSTEM
-- Database : kidney_app
-- =====================================================

DROP DATABASE IF EXISTS kidney_app;

CREATE DATABASE kidney_app;

USE kidney_app;

-- =====================================================
-- USERS TABLE
-- =====================================================

CREATE TABLE users (

    id INT AUTO_INCREMENT PRIMARY KEY,

    username VARCHAR(100) NOT NULL,

    email VARCHAR(150) NOT NULL UNIQUE,

    password VARCHAR(255) NOT NULL,

    profile_photo VARCHAR(255) DEFAULT NULL,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

);

-- =====================================================
-- PREDICTION HISTORY TABLE
-- =====================================================

CREATE TABLE prediction_history (

    id INT AUTO_INCREMENT PRIMARY KEY,

    username VARCHAR(100) NOT NULL,

    prediction_type VARCHAR(50) NOT NULL,

    prediction_result VARCHAR(100) NOT NULL,

    confidence FLOAT,

    prediction_date DATETIME DEFAULT CURRENT_TIMESTAMP

);

-- =====================================================
-- CONTACT MESSAGES
-- =====================================================

CREATE TABLE contact_messages (

    id INT AUTO_INCREMENT PRIMARY KEY,

    name VARCHAR(100),

    email VARCHAR(150),

    subject VARCHAR(200),

    message TEXT,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

);

-- =====================================================
-- FEEDBACK TABLE
-- =====================================================

CREATE TABLE feedback (

    id INT AUTO_INCREMENT PRIMARY KEY,

    username VARCHAR(100),

    rating INT,

    comments TEXT,

    feedback_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP

);

-- =====================================================
-- SHOW TABLES
-- =====================================================

SHOW TABLES;

-- =====================================================
-- SAMPLE ADMIN USER (OPTIONAL)
-- Password: admin123
-- Replace with a hashed password in production
-- =====================================================

INSERT INTO users
(username, email, password)

VALUES

(
'admin',
'admin@gmail.com',
'admin123'
);

-- =====================================================
-- SAMPLE PREDICTION RECORDS (OPTIONAL)
-- =====================================================

INSERT INTO prediction_history
(username, prediction_type, prediction_result, confidence)

VALUES

('admin','CT Scan','Normal',98.50),

('admin','Blood Report','Cancer Detected',95.20);

-- =====================================================
-- VIEW DATA
-- =====================================================

SELECT * FROM users;

SELECT * FROM prediction_history;

SELECT * FROM feedback;

SELECT * FROM contact_messages;