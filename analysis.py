import pandas as pd
import mysql.connector
from getpass import getpass

# Enter MySQL password
password = getpass("Enter MySQL password: ")

# Connect to MySQL
connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password=password,
    database="semiconductor_analytics"
)

# Create cursor
cursor = connection.cursor()

# Retrieve data
query = "SELECT * FROM semiconductor_data_v2"
cursor.execute(query)

# Convert SQL data into Pandas DataFrame
rows = cursor.fetchall()
columns = cursor.column_names

df = pd.DataFrame(rows, columns=columns)

# Display dataset information
print("\nMySQL data retrieved successfully!")
print("\nDataset shape:", df.shape)
print("\nFirst 5 records:")
print(df.head())

# Close connection
cursor.close()
connection.close()

# Exploratory Data Analysis

print("\n--- Dataset Information ---")
df.info()

print("\n--- Column Names ---")
print(df.columns.tolist())

print("\n--- Missing Values ---")
print(df.isnull().sum())

print("\n--- Duplicate Records ---")
print(df.duplicated().sum())

print("\n--- Statistical Summary ---")
print(df.describe())

print("\n--- Test Result Distribution ---")
print(df["test_result"].value_counts())

print("\n--- Process Node Distribution ---")
print(df["process_node"].value_counts())
# KPI Calculation

total_chips = len(df)

passed_chips = (df["test_result"] == "PASS").sum()

failed_chips = (df["test_result"] == "FAIL").sum()

yield_percentage = (passed_chips / total_chips) * 100

failure_percentage = (failed_chips / total_chips) * 100

total_defects = df["defect_count"].sum()

total_wafers = df["wafer_id"].nunique()

total_lots = df["lot_id"].nunique()

total_process_nodes = df["process_node"].nunique()

# Display KPIs

print("\n--- SEMICONDUCTOR KPIs ---")

print("Total Chips:", total_chips)
print("Passed Chips:", passed_chips)
print("Failed Chips:", failed_chips)
print(f"Yield Percentage: {yield_percentage:.2f}%")
print(f"Failure Percentage: {failure_percentage:.2f}%")
print("Total Defects:", total_defects)
print("Total Wafers:", total_wafers)
print("Total Lots:", total_lots)
print("Total Process Nodes:", total_process_nodes)
# Data Visualization

import matplotlib.pyplot as plt
from pathlib import Path

# Create output folder
Path("outputs").mkdir(exist_ok=True)

# PASS vs FAIL Pie Chart

labels = ["Passed Chips", "Failed Chips"]
values = [passed_chips, failed_chips]
colors = ["green", "red"]

plt.figure(figsize=(7, 7))

plt.pie(
    values,
    labels=labels,
    colors=colors,
    autopct="%1.2f%%",
    startangle=90,
    explode=[0, 0.08]
)

plt.title("Semiconductor Chip Yield Analysis")

plt.savefig("outputs/yield_analysis.png",
            dpi=300, bbox_inches="tight")

plt.show()
# Process Node-wise Yield Analysis

node_yield = df.groupby("process_node")["test_result"].apply(
    lambda x: (x == "PASS").mean() * 100
)

node_yield = node_yield.reindex(
    ["7nm", "14nm", "28nm", "45nm"]
)

print("\n--- Process Node-wise Yield ---")
print(node_yield)

# Bar Chart

plt.figure(figsize=(8, 5))

bars = plt.bar(
    node_yield.index,
    node_yield.values,
    color="steelblue"
)

plt.bar_label(bars, fmt="%.2f%%", padding=3)

plt.xlabel("Process Node")
plt.ylabel("Yield Percentage (%)")
plt.title("Process Node-wise Semiconductor Yield")
plt.ylim(0, 105)

plt.tight_layout()

plt.savefig("outputs/process_node_yield.png",
            dpi=300, bbox_inches="tight")

plt.show()
# Wafer-wise Yield Analysis

wafer_yield = df.groupby("wafer_id")["test_result"].apply(
    lambda x: (x == "PASS").mean() * 100
)

wafer_yield = wafer_yield.sort_values(ascending=False)

print("\n--- Wafer-wise Yield ---")
print(wafer_yield)

# Assign colors
colors = [
    "green" if wafer == wafer_yield.idxmax()
    else "red" if wafer == wafer_yield.idxmin()
    else "steelblue"
    for wafer in wafer_yield.index
]

# Bar Chart
plt.figure(figsize=(11, 6))

bars = plt.bar(
    wafer_yield.index,
    wafer_yield.values,
    color=colors
)

plt.bar_label(bars, fmt="%.2f%%", padding=3)

plt.xlabel("Wafer ID")
plt.ylabel("Yield Percentage (%)")
plt.title("Wafer-wise Semiconductor Yield")
plt.ylim(0, 110)

plt.tight_layout()

plt.savefig("outputs/wafer_yield.png",
            dpi=300, bbox_inches="tight")

plt.show()
# Lot-wise Yield Analysis

lot_yield = df.groupby("lot_id")["test_result"].apply(
    lambda x: (x == "PASS").mean() * 100
)

lot_yield = lot_yield.sort_values(ascending=False)

print("\n--- Lot-wise Yield ---")
print(lot_yield)

# Assign colors
colors = [
    "green" if lot == lot_yield.idxmax()
    else "red" if lot == lot_yield.idxmin()
    else "steelblue"
    for lot in lot_yield.index
]

# Bar Chart
plt.figure(figsize=(8, 5))

bars = plt.bar(
    lot_yield.index,
    lot_yield.values,
    color=colors
)

plt.bar_label(bars, fmt="%.2f%%", padding=3)

plt.xlabel("Lot ID")
plt.ylabel("Yield Percentage (%)")
plt.title("Lot-wise Semiconductor Yield")
plt.ylim(0, 110)

plt.tight_layout()

plt.savefig("outputs/lot_yield.png",
            dpi=300, bbox_inches="tight")

plt.show()
# Defect Distribution Analysis

import seaborn as sns

# Filter failed chips
failed_data = df[df["test_result"] == "FAIL"]

# Count each defect type
defect_distribution = failed_data["defect_type"].value_counts()

print("\n--- Defect Distribution ---")
print(defect_distribution)

# Create Seaborn bar chart
plt.figure(figsize=(9, 5))

ax = sns.barplot(
    x=defect_distribution.index,
    y=defect_distribution.values,
    hue=defect_distribution.index,
    palette="viridis",
    legend=False
)

for container in ax.containers:
    ax.bar_label(container, fmt="%.0f", padding=3)
    
plt.xlabel("Defect Type")
plt.ylabel("Number of Failed Chips")
plt.title("Semiconductor Defect Distribution")

plt.ylim(0, defect_distribution.max() + 10)

plt.tight_layout()

plt.savefig("outputs/defect_distribution.png",
            dpi=300, bbox_inches="tight")

plt.show()
# Temperature vs Failure Rate Analysis

df["temperature_group"] = pd.cut(
    df["temperature"],
    bins=[24, 40, 70, 95],
    labels=["Low", "Medium", "High"]
)

temperature_failure = df.groupby(
    "temperature_group", observed=True
)["test_result"].apply(
    lambda x: (x == "FAIL").mean() * 100
)

print("\n--- Temperature vs Failure Rate ---")
print(temperature_failure)

# Create bar chart
plt.figure(figsize=(8, 5))

ax = sns.barplot(
    x=temperature_failure.index,
    y=temperature_failure.values,
    hue=temperature_failure.index,
    palette=["skyblue", "green", "red"],
    legend=False
)

for container in ax.containers:
    ax.bar_label(container, fmt="%.2f%%", padding=3)

plt.xlabel("Temperature Category")
plt.ylabel("Failure Rate (%)")
plt.title("Temperature vs Semiconductor Failure Rate")
plt.ylim(0, 15)

plt.tight_layout()

plt.savefig("outputs/temperature_failure.png",
            dpi=300, bbox_inches="tight")

plt.show()
# Voltage vs Failure Rate Analysis

import numpy as np

nominal_voltage = {
    "7nm": 0.80,
    "14nm": 0.90,
    "28nm": 1.00,
    "45nm": 1.10
}

# Assign nominal voltage
df["nominal_voltage"] = df["process_node"].map(
    nominal_voltage
)

# Calculate voltage deviation
df["voltage_deviation"] = (
    df["voltage"] - df["nominal_voltage"]
).abs()

# Classify voltage
df["voltage_group"] = np.where(
    df["voltage_deviation"] <= 0.030001,
    "Normal",
    "Deviation"
)

# Calculate failure rate
voltage_failure = df.groupby(
    "voltage_group"
)["test_result"].apply(
    lambda x: (x == "FAIL").mean() * 100
)

voltage_failure = voltage_failure.reindex(
    ["Normal", "Deviation"]
)

print("\n--- Voltage vs Failure Rate ---")
print(voltage_failure)

# Generate graph
plt.figure(figsize=(7, 5))

bars = plt.bar(
    voltage_failure.index,
    voltage_failure.values,
    color=["green", "red"]
)

plt.bar_label(bars, fmt="%.2f%%", padding=3)

plt.xlabel("Voltage Category")
plt.ylabel("Failure Rate (%)")
plt.title("Voltage vs Semiconductor Failure Rate")
plt.ylim(0, 15)

plt.tight_layout()

plt.savefig("outputs/voltage_failure.png",
            dpi=300, bbox_inches="tight")

plt.show()
# Frequency vs Failure Rate Analysis

target_frequency = {
    "7nm": 3.2,
    "14nm": 2.8,
    "28nm": 2.0,
    "45nm": 1.5
}

# Assign target frequency
df["target_frequency"] = df["process_node"].map(
    target_frequency
)

# Classify frequency
df["frequency_group"] = np.where(
    df["frequency"].round(2) > df["target_frequency"],
    "Above Target",
    "At or Below Target"
)

# Calculate failure rate
frequency_failure = df.groupby(
    "frequency_group"
)["test_result"].apply(
    lambda x: (x == "FAIL").mean() * 100
)

frequency_failure = frequency_failure.reindex(
    ["At or Below Target", "Above Target"]
)

print("\n--- Frequency vs Failure Rate ---")
print(frequency_failure)

# Generate bar chart
plt.figure(figsize=(8, 5))

bars = plt.bar(
    frequency_failure.index,
    frequency_failure.values,
    color=["green", "red"]
)

plt.bar_label(bars, fmt="%.2f%%", padding=3)

plt.xlabel("Frequency Category")
plt.ylabel("Failure Rate (%)")
plt.title("Frequency vs Semiconductor Failure Rate")
plt.ylim(0, 15)

plt.tight_layout()

plt.savefig("outputs/frequency_failure.png",
            dpi=300, bbox_inches="tight")

plt.show()
# Correlation Heatmap

# Convert PASS and FAIL into numerical values
df["failure_flag"] = (
    df["test_result"] == "FAIL"
).astype(int)

# Calculate frequency deviation
df["frequency_deviation"] = (
    df["frequency"] - df["target_frequency"]
)

# Select numerical columns
correlation_data = df[
    [
        "voltage_deviation",
        "temperature",
        "frequency_deviation",
        "defect_count",
        "failure_flag"
    ]
]

# Calculate correlation matrix
correlation_matrix = correlation_data.corr()

print("\n--- Correlation Matrix ---")
print(correlation_matrix)

# Generate heatmap
plt.figure(figsize=(10, 7))

sns.heatmap(
    correlation_matrix,
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    vmin=-1,
    vmax=1,
    linewidths=0.5
)

plt.title("Semiconductor Correlation Heatmap")

plt.tight_layout()

plt.savefig("outputs/correlation_heatmap.png",
            dpi=300, bbox_inches="tight")

plt.show()
