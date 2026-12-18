import streamlit as st
import pandas as pd
import mysql.connector

# Page configuration
st.set_page_config(
    page_title="Semiconductor Yield Analytics",
    page_icon="📊",
    layout="wide"
)

# Dashboard heading
st.title("VLSI Semiconductor Yield & Defect Analytics")

st.caption("Interactive Semiconductor Analytics Dashboard")

# Enter MySQL password
password = st.sidebar.text_input(
    "Enter MySQL Password",
    type="password"
)

if not password:
    st.info("Enter your MySQL password to continue.")
    st.stop()

# Connect to MySQL database
try:
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password=password,
        database="semiconductor_analytics"
    )

    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM semiconductor_data_v2"
    )

    rows = cursor.fetchall()
    columns = cursor.column_names

    df = pd.DataFrame(rows, columns=columns)

    cursor.close()
    connection.close()

    st.success("MySQL connected successfully!")

except mysql.connector.Error as error:
    st.error(f"Database connection failed: {error}")
    st.stop()# Interactive Sidebar Filters

st.sidebar.header("Dashboard Filters")

# Process node filter
selected_nodes = st.sidebar.multiselect(
    "Select Process Node",
    options=sorted(df["process_node"].unique()),
    default=sorted(df["process_node"].unique())
)

# Wafer filter
selected_wafers = st.sidebar.multiselect(
    "Select Wafer ID",
    options=sorted(df["wafer_id"].unique()),
    default=sorted(df["wafer_id"].unique())
)

# Lot filter
selected_lots = st.sidebar.multiselect(
    "Select Lot ID",
    options=sorted(df["lot_id"].unique()),
    default=sorted(df["lot_id"].unique())
)

# Apply filters
df = df[
    (df["process_node"].isin(selected_nodes)) &
    (df["wafer_id"].isin(selected_wafers)) &
    (df["lot_id"].isin(selected_lots))
].copy()

# Handle empty results
if df.empty:
    st.warning("No records match the selected filters.")
    st.stop()

# KPI Calculations

total_chips = len(df)

passed_chips = (df["test_result"] == "PASS").sum()

failed_chips = (df["test_result"] == "FAIL").sum()

yield_percentage = (passed_chips / total_chips) * 100

failure_percentage = (failed_chips / total_chips) * 100

total_defects = df["defect_count"].sum()

# Display KPI cards

st.subheader("Key Performance Indicators")

col1, col2, col3 = st.columns(3)

col1.metric("Total Chips", total_chips, border=True)

col2.metric("Passed Chips", passed_chips, border=True)

col3.metric("Failed Chips", failed_chips, border=True)

col4, col5, col6 = st.columns(3)

col4.metric("Yield Percentage",
            f"{yield_percentage:.2f}%", border=True)

col5.metric("Failure Percentage",
            f"{failure_percentage:.2f}%", border=True)

col6.metric("Total Defects", total_defects, border=True)

st.divider()
# Dashboard Visualizations

import matplotlib.pyplot as plt
import seaborn as sns

st.subheader("Semiconductor Yield Analysis")

chart1, chart2 = st.columns(2)

# Overall Yield Pie Chart

with chart1:

    st.markdown("#### Overall Chip Yield")

    fig1, ax1 = plt.subplots(figsize=(6, 5))

    ax1.pie(
        [passed_chips, failed_chips],
        labels=["PASS", "FAIL"],
        colors=["green", "red"],
        autopct="%1.2f%%",
        startangle=90
    )

    st.pyplot(fig1)
    plt.close(fig1)

# Process Node-wise Yield

with chart2:

    st.markdown("#### Process Node-wise Yield")

    node_yield = df.groupby(
        "process_node"
    )["test_result"].apply(
        lambda x: (x == "PASS").mean() * 100
    )

    fig2, ax2 = plt.subplots(figsize=(6, 5))

    bars = ax2.bar(
        node_yield.index,
        node_yield.values,
        color="steelblue"
    )

    ax2.bar_label(bars, fmt="%.2f%%", padding=3)

    ax2.set_xlabel("Process Node")
    ax2.set_ylabel("Yield Percentage (%)")
    ax2.set_ylim(0, 110)

    fig2.tight_layout()

    st.pyplot(fig2)
    plt.close(fig2)

st.divider()
# Wafer-wise and Lot-wise Yield Analysis

st.subheader("Wafer and Lot Performance")

chart3, chart4 = st.columns(2)

# Wafer-wise Yield

with chart3:

    st.markdown("#### Wafer-wise Yield")

    wafer_yield = df.groupby(
        "wafer_id"
    )["test_result"].apply(
        lambda x: (x == "PASS").mean() * 100
    )

    wafer_yield = wafer_yield.sort_values(
        ascending=False
    )

    fig3, ax3 = plt.subplots(figsize=(8, 5))

    bars = ax3.bar(
        wafer_yield.index,
        wafer_yield.values,
        color="steelblue"
    )

    ax3.bar_label(bars, fmt="%.1f%%", padding=3)

    ax3.set_xlabel("Wafer ID")
    ax3.set_ylabel("Yield Percentage (%)")
    ax3.set_ylim(0, 115)

    fig3.tight_layout()

    st.pyplot(fig3)
    plt.close(fig3)

# Lot-wise Yield

with chart4:

    st.markdown("#### Lot-wise Yield")

    lot_yield = df.groupby(
        "lot_id"
    )["test_result"].apply(
        lambda x: (x == "PASS").mean() * 100
    )

    lot_yield = lot_yield.sort_values(
        ascending=False
    )

    fig4, ax4 = plt.subplots(figsize=(8, 5))

    bars = ax4.bar(
        lot_yield.index,
        lot_yield.values,
        color="teal"
    )

    ax4.bar_label(bars, fmt="%.1f%%", padding=3)

    ax4.set_xlabel("Lot ID")
    ax4.set_ylabel("Yield Percentage (%)")
    ax4.set_ylim(0, 115)

    fig4.tight_layout()

    st.pyplot(fig4)
    plt.close(fig4)

st.divider()
# Defect Distribution Analysis

st.subheader("Semiconductor Defect Analysis")

# Filter failed chips
failed_data = df[df["test_result"] == "FAIL"]

if failed_data.empty:

    st.info("No failed chips in the selected data.")

else:

    defect_distribution = failed_data[
        "defect_type"
    ].value_counts()

    fig5, ax5 = plt.subplots(figsize=(9, 4))

    bars = ax5.barh(
        defect_distribution.index,
        defect_distribution.values,
        color="steelblue"
    )

    ax5.bar_label(bars, padding=5)

    ax5.invert_yaxis()

    ax5.set_xlabel("Number of Failed Chips")
    ax5.set_ylabel("Defect Type")

    ax5.set_xlim(
        0, defect_distribution.max() * 1.2
    )

    fig5.tight_layout()

    st.pyplot(fig5)
    plt.close(fig5)

st.divider()

# Operating Conditions Analysis

import numpy as np

st.subheader("Operating Conditions Analysis")

# Temperature classification

df["temperature_group"] = pd.cut(
    df["temperature"],
    bins=[24, 40, 70, 95],
    labels=["Low", "Medium", "High"]
)

# Voltage classification

nominal_voltage = {
    "7nm": 0.80,
    "14nm": 0.90,
    "28nm": 1.00,
    "45nm": 1.10
}

df["nominal_voltage"] = df["process_node"].map(
    nominal_voltage
)

df["voltage_deviation"] = (
    df["voltage"] - df["nominal_voltage"]
).abs()

df["voltage_group"] = np.where(
    df["voltage_deviation"] <= 0.030001,
    "Normal",
    "Deviation"
)

# Frequency classification

target_frequency = {
    "7nm": 3.2,
    "14nm": 2.8,
    "28nm": 2.0,
    "45nm": 1.5
}

df["target_frequency"] = df["process_node"].map(
    target_frequency
)

df["frequency_group"] = np.where(
    df["frequency"].round(2) > df["target_frequency"],
    "Above Target",
    "At or Below Target"
)

# Function to generate failure rate graphs

def failure_chart(column, title):

    failure_rate = df.groupby(
        column, observed=True
    )["test_result"].apply(
        lambda x: (x == "FAIL").mean() * 100
    )

    fig, ax = plt.subplots(figsize=(6, 5))

    bars = ax.bar(
        failure_rate.index,
        failure_rate.values,
        color="steelblue"
    )

    ax.bar_label(bars, fmt="%.2f%%", padding=3)

    ax.set_ylabel("Failure Rate (%)")

    ax.set_ylim(
        0, max(15, failure_rate.max() * 1.2)
    )

    ax.tick_params(axis="x", labelrotation=15)

    fig.tight_layout()

    st.markdown(f"#### {title}")

    st.pyplot(fig)
    plt.close(fig)

# Display three graphs

chart6, chart7, chart8 = st.columns(3)

with chart6:
    failure_chart(
        "temperature_group",
        "Temperature Analysis"
    )

with chart7:
    failure_chart(
        "voltage_group",
        "Voltage Analysis"
    )

with chart8:
    failure_chart(
        "frequency_group",
        "Frequency Analysis"
    )

st.divider()
# Dynamic Correlation Heatmap

st.subheader("Correlation Analysis")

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

# Check whether enough data is available

if len(correlation_data) < 2:

    st.info("Not enough records for correlation analysis.")

else:

    correlation_matrix = correlation_data.corr()

    fig9, ax9 = plt.subplots(figsize=(10, 6))

    sns.heatmap(
        correlation_matrix,
        annot=True,
        cmap="coolwarm",
        fmt=".2f",
        vmin=-1,
        vmax=1,
        linewidths=0.5,
        ax=ax9
    )

    ax9.set_title("Semiconductor Correlation Heatmap")

    fig9.tight_layout()

    st.pyplot(fig9)
    plt.close(fig9)

st.divider()
# Display semiconductor dataset
st.subheader("Semiconductor Dataset")

st.write("Total Records:", len(df))

st.dataframe(df)
# CSV Download Option

st.subheader("Export Semiconductor Data")

# Select original dataset columns
export_columns = [
    "chip_id",
    "wafer_id",
    "lot_id",
    "process_node",
    "voltage",
    "temperature",
    "frequency",
    "defect_count",
    "defect_type",
    "test_result"
]

# Convert filtered data into CSV
csv_data = df[export_columns].to_csv(
    index=False
).encode("utf-8")

# Create download button
st.download_button(
    label="Download Filtered Data (CSV)",
    data=csv_data,
    file_name="semiconductor_filtered_data.csv",
    mime="text/csv"
)

st.caption(
    f"Available records for download: {len(df)}"
)