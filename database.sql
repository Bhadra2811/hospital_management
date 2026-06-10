CREATE DATABASE hospital_app;

USE hospital_app;

CREATE TABLE patients (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    age INT,
    gender VARCHAR(20),
    phone VARCHAR(20),
    symptoms TEXT
);