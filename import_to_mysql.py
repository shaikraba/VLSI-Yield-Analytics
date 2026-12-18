
import csv
import mysql.connector
from getpass import getpass

password = getpass("Enter MySQL password: ")

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password=password,
    database="semiconductor_analytics"
)

cursor = connection.cursor()

file_path = "data/processed/cleaned_semiconductor_data_v2.csv"

query = """
INSERT INTO semiconductor_data_v2
(chip_id, wafer_id, lot_id, process_node, voltage,
 temperature, frequency, defect_count, defect_type, test_result)
VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
"""

with open(file_path, "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    rows = [
        (
            row["chip_id"],
            row["wafer_id"],
            row["lot_id"],
            row["process_node"],
            float(row["voltage"]),
            float(row["temperature"]),
            float(row["frequency"]),
            int(row["defect_count"]),
            row["defect_type"],
            row["test_result"]
        )
        for row in reader
    ]

cursor.executemany(query, rows)
connection.commit()

print("Total records imported:", cursor.rowcount)

cursor.close()
connection.close()
