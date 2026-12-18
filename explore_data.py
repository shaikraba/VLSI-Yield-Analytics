
import pandas as pd

# 1. Load the CSV dataset
df = pd.read_csv("data/raw/semiconductor_data.csv")

# 2. Display first 5 records
print("\nFIRST 5 RECORDS")
print(df.head())

# 3. Display last 5 records
print("\nLAST 5 RECORDS")
print(df.tail())

# 4. Find number of rows and columns
print("\nDATASET SHAPE")
print(df.shape)

# 5. Display column names
print("\nCOLUMN NAMES")
print(df.columns)

# 6. Display data types
print("\nDATA TYPES")
print(df.dtypes)

# 7. Display dataset information
print("\nDATASET INFORMATION")
df.info()

# 8. Display statistical summary
print("\nSTATISTICAL SUMMARY")
print(df.describe())

# 9. Count PASS and FAIL chips
print("\nCHIP TEST RESULTS")
print(df["test_result"].value_counts())

# 10. Check missing values
print("\nMISSING VALUES")
print(df.isnull().sum())
