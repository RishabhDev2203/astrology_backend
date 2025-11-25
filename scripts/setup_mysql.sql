-- MySQL Database Setup Script for Astrology Backend
-- Run this script to create the database and user

-- Create database
CREATE DATABASE IF NOT EXISTS astrology_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

-- Create user (replace 'your_password' with a strong password)
CREATE USER IF NOT EXISTS 'root'@'localhost' IDENTIFIED BY 'root';

-- Grant privileges
GRANT ALL PRIVILEGES ON astrology_db.* TO 'root'@'localhost';

-- Apply changes
FLUSH PRIVILEGES;

-- Use the database
USE astrology_db;

-- Note: Tables will be created automatically by SQLAlchemy when you run the application

