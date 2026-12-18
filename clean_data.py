import pandas as pd
from pathlib import Path

# STEP 1: Load the updated dataset
df = pd.read_csv(
    "data/raw/semiconductor_data_v2.csv"
)

print("ORIGINAL DATA:", df.shape)

# STEP 2: Check missing values
print("\nMISSING VALUES:")
print(df.isnull().sum())

# STEP 3: Check duplicate records
print("\nDUPLICATE ROWS:")
print(df.duplicated().sum())

# STEP 4: Check duplicate chip IDs
print("\nDUPLICATE CHIP IDs:")
print(df["chip_id"].duplicated().sum())

# STEP 5: Check invalid process nodes
valid_nodes = ["7nm", "14nm", "28nm", "45nm"]

invalid_nodes = df[
    ~df["process_node"].isin(valid_nodes)
]

print("\nINVALID PROCESS NODES:")
print(len(invalid_nodes))

# STEP 6: Check invalid voltage values
nominal_voltage = df["process_node"].map({
    "7nm": 0.80,
    "14nm": 0.90,
    "28nm": 1.00,
    "45nm": 1.10
})

invalid_voltage = df[
    ~df["voltage"].between(
        nominal_voltage - 0.20,
        nominal_voltage + 0.20
    )
]

print("\nINVALID VOLTAGE RECORDS:")
print(len(invalid_voltage))

# STEP 7: Check invalid temperature values
invalid_temperature = df[
    ~df["temperature"].between(25, 95)
]

print("\nINVALID TEMPERATURE RECORDS:")
print(len(invalid_temperature))

# STEP 8: Check invalid frequency values
target_frequency = df["process_node"].map({
    "7nm": 3.2,
    "14nm": 2.8,
    "28nm": 2.0,
    "45nm": 1.5
})

invalid_frequency = df[
    ~df["frequency"].between(
        target_frequency - 1.25,
        target_frequency + 1.25
    )
]

print("\nINVALID FREQUENCY RECORDS:")
print(len(invalid_frequency))

# STEP 9: Check invalid test results
invalid_results = df[
    ~df["test_result"].isin(["PASS", "FAIL"])
]

print("\nINVALID TEST RESULTS:")
print(len(invalid_results))

# STEP 10: Create a cleaned copy
clean_df = df.drop_duplicates().copy()

# STEP 11: Correct PASS records
pass_mask = clean_df["test_result"] == "PASS"

clean_df.loc[pass_mask, "defect_count"] = 0
clean_df.loc[pass_mask, "defect_type"] = "No Defect"

# STEP 12: Validate FAIL records
valid_defects = [
    "Timing Failure",
    "Leakage",
    "Short Circuit",
    "Open Circuit"
]

invalid_defects = clean_df[
    (clean_df["test_result"] == "FAIL") &
    (
        ~clean_df["defect_count"].isin([1, 2, 3, 4]) |
        ~clean_df["defect_type"].isin(valid_defects)
    )
]

print("\nINVALID FAILED CHIP RECORDS:")
print(len(invalid_defects))

# STEP 13: Final validation
validation_errors = (
    clean_df.isnull().sum().sum()
    + clean_df["chip_id"].duplicated().sum()
    + len(invalid_nodes)
    + len(invalid_voltage)
    + len(invalid_temperature)
    + len(invalid_frequency)
    + len(invalid_results)
    + len(invalid_defects)
)

if validation_errors > 0:
    print("\nVALIDATION FAILED!")
    print("Review the invalid records before saving.")
    raise SystemExit(1)

# STEP 14: Save the cleaned dataset
output_folder = Path("data/processed")
output_folder.mkdir(parents=True, exist_ok=True)

clean_df.to_csv(
    output_folder / "cleaned_semiconductor_data_v2.csv",
    index=False
)

print("\nCLEANING COMPLETED!")
print("Cleaned dataset shape:", clean_df.shape)
print("Cleaned file saved successfully!")

print("\nPROCESS NODE DISTRIBUTION:")
print(clean_df["process_node"].value_counts())

print("\nTEST RESULTS:")
print(clean_df["test_result"].value_counts())