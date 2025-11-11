-- Step 1: Use the existing database
USE VehicleManagementDB;

-- Step 2: Drop existing tables (if they exist)
DROP TABLE IF EXISTS Trip_Records;
DROP TABLE IF EXISTS Maintenance_History;
DROP TABLE IF EXISTS Fuel_Records;
DROP TABLE IF EXISTS Driver_Info;
DROP TABLE IF EXISTS Vehicle_Details;

-- Step 3: Create tables and insert sample data
-- (Then continue with CREATE TABLE and INSERT statements)
-- 1. Vehicle_Details table
CREATE TABLE Vehicle_Details (
    vehicle_id INT PRIMARY KEY AUTO_INCREMENT,
    vehicle_number VARCHAR(20) NOT NULL,
    vehicle_type VARCHAR(20) NOT NULL,
    manufacturer VARCHAR(50),
    model VARCHAR(50),
    year_of_manufacture YEAR,
    capacity INT
);

-- 2. Driver_Info table
CREATE TABLE Driver_Info (
    driver_id INT PRIMARY KEY AUTO_INCREMENT,
    driver_name VARCHAR(50) NOT NULL,
    license_number VARCHAR(20) NOT NULL UNIQUE,
    phone_number VARCHAR(15),
    hire_date DATE
);

-- 3. Fuel_Records table
CREATE TABLE Fuel_Records (
    fuel_id INT PRIMARY KEY AUTO_INCREMENT,
    vehicle_id INT,
    fuel_date DATE,
    liters DECIMAL(5,2),
    cost DECIMAL(10,2),
    fuel_station VARCHAR(50),
    FOREIGN KEY (vehicle_id) REFERENCES Vehicle_Details(vehicle_id)
);

-- 4. Maintenance_History table
CREATE TABLE Maintenance_History (
    maintenance_id INT PRIMARY KEY AUTO_INCREMENT,
    vehicle_id INT,
    maintenance_date DATE,
    description VARCHAR(100),
    cost DECIMAL(10,2),
    FOREIGN KEY (vehicle_id) REFERENCES Vehicle_Details(vehicle_id)
);

-- 5. Trip_Records table
CREATE TABLE Trip_Records (
    trip_id INT PRIMARY KEY AUTO_INCREMENT,
    vehicle_id INT,
    driver_id INT,
    trip_date DATE,
    start_location VARCHAR(50),
    end_location VARCHAR(50),
    distance_km DECIMAL(6,2),
    FOREIGN KEY (vehicle_id) REFERENCES Vehicle_Details(vehicle_id),
    FOREIGN KEY (driver_id) REFERENCES Driver_Info(driver_id)
);
