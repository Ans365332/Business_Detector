CREATE DATABASE business_detector;

USE business_detector;

CREATE TABLE businesses (
    id INT AUTO_INCREMENT PRIMARY KEY,
    business_id VARCHAR(255) UNIQUE,
    place_id VARCHAR(255),
    name VARCHAR(255),
    address TEXT,
    postcode VARCHAR(50),
    category VARCHAR(100),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);