
import pandas as pd
import numpy as np
from pathlib import Path

# STEP 1: Create a random number generator
rng = np.random.default_rng(42)

# STEP 2: Decide how many chip records we need
total_chips = 1000

# STEP 3: Generate chip information
chip_id = [f"C{i:04d}" for i in range(1, total_chips + 1)]

wafer_id = rng.choice(
    [f"W{i:02d}" for i in range(1, 11)],
    total_chips
)

lot_id = rng.choice(
    [f"L{i:02d}" for i in range(1, 6)],
    total_chips
)
process_node = np.repeat(
    ["7nm", "14nm", "28nm", "45nm"],
    250
)

rng.shuffle(process_node)
# STEP 4: Generate manufacturing parameters

node_parameters = {
    "7nm": (0.80, 3.2),
    "14nm": (0.90, 2.8),
    "28nm": (1.00, 2.0),
    "45nm": (1.10, 1.5)
}

nominal_voltage = np.array([
    node_parameters[node][0]
    for node in process_node
])

target_frequency = np.array([
    node_parameters[node][1]
    for node in process_node
])

voltage = np.round(
    rng.normal(nominal_voltage, 0.04), 2
)

temperature = rng.integers(25, 96, total_chips)

frequency = np.round(
    rng.normal(target_frequency, 0.25), 2
)
# STEP 5: Create a simulated failure probability

failure_probability = (
    0.03
    + np.maximum(temperature - 70, 0) * 0.002
    + np.abs(voltage - nominal_voltage) * 0.8
    + np.maximum(frequency - target_frequency, 0) * 0.15
)

failure_probability = np.clip(
    failure_probability, 0.02, 0.65
)

failure_probability = np.clip(failure_probability, 0.02, 0.65)

# STEP 6: Generate PASS or FAIL results
failed = rng.random(total_chips) < failure_probability

test_result = np.where(failed, "FAIL", "PASS")

# STEP 7: Generate defect information

defect_count = np.where(
    failed,
    rng.integers(1, 5, total_chips),
    0
)

defect_types = np.full(
    total_chips, "No Defect", dtype=object
)

defect_types[failed] = rng.choice(
    ["Timing Failure", "Leakage",
     "Short Circuit", "Open Circuit"],
    failed.sum()
)

# STEP 8: Create a DataFrame
df = pd.DataFrame({
    "chip_id": chip_id,
    "wafer_id": wafer_id,
    "lot_id": lot_id,
    "process_node": process_node,
    "voltage": voltage,
    "temperature": temperature,
    "frequency": frequency,
    "defect_count": defect_count,
    "defect_type": defect_types,
    "test_result": test_result
})

# STEP 9: Save the dataset as a CSV file
output_folder = Path("data/raw")
output_folder.mkdir(parents=True, exist_ok=True)

df.to_csv(
    output_folder / "semiconductor_data_v2.csv",
    index=False
)

# STEP 10: Display the results
print("Dataset created successfully!")
print("\nFirst 5 records:")
print(df.head())

print("\nDataset shape:")
print(df.shape)

print("\nTest results:")
print(df["test_result"].value_counts())
print("\nProcess node distribution:")
print(df["process_node"].value_counts())