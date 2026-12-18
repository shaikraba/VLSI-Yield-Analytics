-- VLSI Semiconductor Yield & Defect Analytics
-- Database Setup

CREATE DATABASE IF NOT EXISTS semiconductor_analytics;

USE semiconductor_analytics;

CREATE TABLE IF NOT EXISTS semiconductor_data_v2 (
    chip_id VARCHAR(20) PRIMARY KEY,
    wafer_id VARCHAR(20),
    lot_id VARCHAR(20),
    process_node VARCHAR(20),
    voltage FLOAT,
    temperature FLOAT,
    frequency FLOAT,
    defect_count INT,
    defect_type VARCHAR(50),
    test_result VARCHAR(10)
);