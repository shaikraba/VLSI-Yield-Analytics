
# VLSI Semiconductor Yield & Defect Analytics

An end-to-end semiconductor data analytics project using Python, SQL, MySQL and Streamlit to analyze chip manufacturing yield, defect patterns and operating conditions.

## Project Overview

This project simulates a semiconductor manufacturing dataset and implements a complete data analytics workflow, from data generation and validation to database integration, analytical reporting and interactive visualization.

The objective is to identify yield variations, analyze defect distributions and explore relationships between operating conditions and chip failure rates.

## Project Objectives

- Generate a synthetic semiconductor manufacturing dataset.
- Perform data cleaning and validation.
- Store structured semiconductor data in MySQL.
- Analyze manufacturing yield using SQL.
- Identify defect patterns across process nodes, wafers and lots.
- Analyze temperature, voltage and frequency conditions.
- Develop an interactive analytics dashboard.
- Enable filtered data export for further analysis.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data processing and analysis |
| Pandas | Data cleaning and manipulation |
| NumPy | Synthetic data generation and numerical operations |
| MySQL | Relational database storage |
| SQL | Data querying and analytical reporting |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Streamlit | Interactive dashboard development |
| VS Code | Development environment |
| Git | Version control |

## Project Architecture

```text
Synthetic Data Generation
          |
          v
      Raw CSV Data
          |
          v
Data Cleaning and Validation
          |
          v
    Processed CSV Data
          |
          v
      MySQL Database
          |
          v
   SQL and Python Analysis
          |
          v
    Data Visualization
          |
          v
   Streamlit Dashboard
          |
          v
    Filtered CSV Export
```

## Dataset Description

The dataset contains 1,000 synthetic semiconductor chip records with 10 attributes.

| Column | Description |
|---|---|
| chip_id | Unique chip identifier |
| wafer_id | Wafer identifier |
| lot_id | Manufacturing lot identifier |
| process_node | Semiconductor technology node |
| voltage | Chip operating voltage |
| temperature | Operating temperature |
| frequency | Operating frequency |
| defect_count | Number of recorded defects |
| defect_type | Assigned defect category |
| test_result | PASS or FAIL status |

### Process Nodes

- 7nm
- 14nm
- 28nm
- 45nm

## Key Performance Indicators

| Metric | Result |
|---|---:|
| Total Chips | 1,000 |
| Passed Chips | 918 |
| Failed Chips | 82 |
| Overall Yield | 91.80% |
| Failure Rate | 8.20% |
| Total Defects | 221 |
| Total Wafers | 10 |
| Total Lots | 5 |
| Process Nodes | 4 |

## SQL Analysis

The project includes nine SQL analyses:

1. Overall semiconductor yield analysis
2. Process node-wise yield analysis
3. Wafer-wise yield analysis
4. Lot-wise yield analysis
5. Defect distribution analysis
6. Temperature analysis
7. Voltage deviation analysis
8. Frequency analysis
9. Final KPI summary

SQL concepts implemented:

- Filtering and sorting
- Aggregate functions
- GROUP BY
- Conditional expressions using CASE
- DISTINCT
- Percentage calculations

## Key Findings

### Process Node Performance

| Process Node | Total Chips | Passed | Failed | Yield |
|---|---:|---:|---:|---:|
| 7nm | 250 | 235 | 15 | 94.00% |
| 14nm | 250 | 234 | 16 | 93.60% |
| 28nm | 250 | 225 | 25 | 90.00% |
| 45nm | 250 | 224 | 26 | 89.60% |

### Additional Findings

- The 7nm process node recorded the highest yield in the simulated dataset.
- Wafer W08 achieved the highest wafer-level yield of 96.30%.
- Lot L04 recorded the highest lot-level yield of 95.16%.
- Open Circuit was the most frequently assigned defect category among failed chips.
- Chips operating above their target frequency recorded a higher failure rate.
- Chips with greater voltage deviation recorded a higher failure rate.
- Defect count showed a strong positive correlation with failure status, partly due to the synthetic data generation rules.

## Data Visualization

The project includes the following visualizations:

- Overall chip yield
- Process node-wise yield
- Wafer-wise yield
- Lot-wise yield
- Defect distribution
- Temperature-wise failure rate
- Voltage deviation failure rate
- Frequency-wise failure rate
- Correlation heatmap

### Overall Yield Analysis

![Overall Yield](outputs/yield_analysis.png)

### Process Node-wise Yield

![Process Node Yield](outputs/process_node_yield.png)

### Defect Distribution

![Defect Distribution](outputs/defect_distribution.png)

### Correlation Analysis

![Correlation Heatmap](outputs/correlation_heatmap.png)

## Interactive Dashboard

The Streamlit dashboard provides:

- MySQL database connectivity
- Dynamic KPI cards
- Process node filters
- Wafer ID filters
- Lot ID filters
- Interactive analytical visualizations
- Semiconductor dataset preview
- Filtered CSV data download
- Password-masked database authentication

### Dashboard Overview

![Dashboard Overview](screenshots/dashboard_overview.png)

### Interactive Filtering

The dashboard dynamically updates KPIs and visualizations
based on selected process nodes, wafers and lots.

The following example shows the performance of the 7nm process node.

![Interactive Filters](screenshots/interactive_filters.png)

## Project Structure

```text
VLSI-Yield-Analytics/
|
|-- .streamlit/
|   |-- config.toml
|
|-- data/
|   |-- raw/
|   |-- processed/
|
|-- outputs/
|
|-- screenshots/
|   |-- dashboard_overview.png
|   |-- interactive_filters.png
|
|-- sql/
|   |-- setup_database.sql
|   |-- analysis_queries.sql
|
|-- generate_data.py
|-- clean_data.py
|-- explore_data.py
|-- import_to_mysql.py
|-- analysis.py
|-- dashboard.py
|-- requirements.txt
|-- .gitignore
|-- README.md
```

## Installation and Setup

### 1. Prerequisites

- Python
- MySQL Server 8.0
- Git
- MySQL Workbench (optional)

### 2. Create a Virtual Environment

```powershell
python -m venv .venv
```

Activate the environment on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```powershell
python -m pip install -r requirements.txt
```

### 4. Set Up the Database

Execute the following SQL file using MySQL Workbench or a MySQL client:

```text
sql/setup_database.sql
```

### 5. Generate and Clean the Dataset

```powershell
python generate_data.py
python clean_data.py
```

### 6. Import Data into MySQL

```powershell
python import_to_mysql.py
```

Enter your local MySQL password when prompted.

Run the import on an empty target table to avoid duplicate primary key errors.

### 7. Perform SQL Analysis

Execute:

```text
sql/analysis_queries.sql
```

### 8. Perform Python Analysis

```powershell
python analysis.py
```

### 9. Launch the Dashboard

```powershell
streamlit run dashboard.py --server.address 127.0.0.1
```

Open the dashboard in your browser:

```text
http://localhost:8501
```

Enter your local MySQL password in the sidebar.

## Security Practices

- Database passwords are not hardcoded in the main application scripts.
- Passwords are entered securely during execution.
- Virtual environments and temporary files are excluded using .gitignore.
- The dashboard is configured for local execution.

## Project Limitations

- The dataset is synthetic and does not represent actual semiconductor manufacturing records.
- Operating thresholds are selected for educational analysis.
- Wafer and lot identifiers are simulated independently.
- Statistical correlations do not establish causal relationships.
- The findings should not be generalized to real semiconductor fabrication processes.

## Future Enhancements

- Automated ETL pipelines
- Advanced SQL queries and window functions
- Database indexing and query optimization
- Machine learning-based chip failure prediction
- Real-world semiconductor dataset integration
- Cloud database integration
- Secure dashboard deployment

## Learning Outcomes

Through this project, I gained practical experience in:

- Python programming
- Data cleaning and validation
- Relational database management
- SQL-based data analysis
- Exploratory data analysis
- KPI development
- Data visualization
- Interactive dashboard development
- End-to-end data analytics workflows
- Semiconductor yield and defect analysis

## Conclusion

This project demonstrates the integration of semiconductor domain knowledge with data analytics technologies. It provides a practical foundation for semiconductor manufacturing analytics, data analyst and data engineering applications.
