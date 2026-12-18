-- VLSI Semiconductor Yield & Defect Analytics
-- SQL Analysis Queries

USE semiconductor_analytics;

-- 1. Overall Semiconductor Yield Analysis

SELECT
    COUNT(*) AS total_chips,
    SUM(test_result = 'PASS') AS passed_chips,
    SUM(test_result = 'FAIL') AS failed_chips,
    ROUND(AVG(test_result = 'PASS') * 100, 2) AS yield_percentage,
    ROUND(AVG(test_result = 'FAIL') * 100, 2) AS failure_percentage
FROM semiconductor_data_v2;


-- 2. Process Node-wise Yield Analysis

SELECT
    process_node,
    COUNT(*) AS total_chips,
    SUM(test_result = 'PASS') AS passed_chips,
    SUM(test_result = 'FAIL') AS failed_chips,
    ROUND(AVG(test_result = 'PASS') * 100, 2) AS yield_percentage
FROM semiconductor_data_v2
GROUP BY process_node
ORDER BY yield_percentage DESC;


-- 3. Wafer-wise Yield Analysis

SELECT
    wafer_id,
    COUNT(*) AS total_chips,
    SUM(test_result = 'PASS') AS passed_chips,
    SUM(test_result = 'FAIL') AS failed_chips,
    ROUND(AVG(test_result = 'PASS') * 100, 2) AS yield_percentage
FROM semiconductor_data_v2
GROUP BY wafer_id
ORDER BY yield_percentage DESC;


-- 4. Lot-wise Yield Analysis

SELECT
    lot_id,
    COUNT(*) AS total_chips,
    SUM(test_result = 'PASS') AS passed_chips,
    SUM(test_result = 'FAIL') AS failed_chips,
    ROUND(AVG(test_result = 'PASS') * 100, 2) AS yield_percentage
FROM semiconductor_data_v2
GROUP BY lot_id
ORDER BY yield_percentage DESC;


-- 5. Defect Distribution Analysis

SELECT
    defect_type,
    COUNT(*) AS affected_chips,
    SUM(defect_count) AS total_defects
FROM semiconductor_data_v2
WHERE test_result = 'FAIL'
GROUP BY defect_type
ORDER BY affected_chips DESC;


-- 6. Temperature Impact Analysis

SELECT
    CASE
        WHEN temperature <= 40 THEN 'Low'
        WHEN temperature <= 70 THEN 'Medium'
        ELSE 'High'
    END AS temperature_group,
    COUNT(*) AS total_chips,
    SUM(test_result = 'FAIL') AS failed_chips,
    ROUND(AVG(test_result = 'FAIL') * 100, 2) AS failure_rate
FROM semiconductor_data_v2
GROUP BY temperature_group;


-- 7. Voltage Deviation Analysis

SELECT
    CASE
        WHEN ABS(voltage -
            CASE process_node
                WHEN '7nm' THEN 0.80
                WHEN '14nm' THEN 0.90
                WHEN '28nm' THEN 1.00
                WHEN '45nm' THEN 1.10
            END
        ) <= 0.030001 THEN 'Normal'
        ELSE 'Deviation'
    END AS voltage_group,
    COUNT(*) AS total_chips,
    SUM(test_result = 'FAIL') AS failed_chips,
    ROUND(AVG(test_result = 'FAIL') * 100, 2) AS failure_rate
FROM semiconductor_data_v2
GROUP BY voltage_group;


-- 8. Frequency Impact Analysis

SELECT
    CASE
        WHEN ROUND(frequency, 2) >
            CASE process_node
                WHEN '7nm' THEN 3.2
                WHEN '14nm' THEN 2.8
                WHEN '28nm' THEN 2.0
                WHEN '45nm' THEN 1.5
            END
        THEN 'Above Target'
        ELSE 'At or Below Target'
    END AS frequency_group,
    COUNT(*) AS total_chips,
    SUM(test_result = 'FAIL') AS failed_chips,
    ROUND(AVG(test_result = 'FAIL') * 100, 2) AS failure_rate
FROM semiconductor_data_v2
GROUP BY frequency_group;


-- 9. Final KPI Summary

SELECT
    COUNT(*) AS total_chips,
    SUM(test_result = 'PASS') AS passed_chips,
    SUM(test_result = 'FAIL') AS failed_chips,
    ROUND(AVG(test_result = 'PASS') * 100, 2) AS yield_percentage,
    ROUND(AVG(test_result = 'FAIL') * 100, 2) AS failure_percentage,
    SUM(defect_count) AS total_defects,
    COUNT(DISTINCT wafer_id) AS total_wafers,
    COUNT(DISTINCT lot_id) AS total_lots,
    COUNT(DISTINCT process_node) AS total_process_nodes
FROM semiconductor_data_v2;