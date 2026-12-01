
import pandas as pd
from sqlalchemy import create_engine, URL

# Database connection
connection_url = URL.create(
    drivername="mysql+pymysql",
    username="root",
    password="UR_DB_PASSWORD",
    host="localhost",
    port=3306,
    database="uber_analysis"
)

engine = create_engine(connection_url)

# Load dataset
df = pd.read_sql("SELECT * FROM trips_clean", engine)

# 1. Dataset information
print("\n--- DATASET INFORMATION ---")
print(df.info())

# 2. Missing values
print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

# 3. Statistical analysis
print("\n--- STATISTICAL SUMMARY ---")
print(df.describe())

# 4. Revenue analysis
print("\n--- REVENUE ANALYSIS ---")
print("Total Revenue:", df["fare_amount"].sum())

# 5. Vehicle analysis
print("\n--- VEHICLE ANALYSIS ---")
print(df.groupby("Vehicle")["fare_amount"].sum())

# 6. Payment analysis
print("\n--- PAYMENT ANALYSIS ---")
print(df["Payment_type"].value_counts())

engine.dispose()
