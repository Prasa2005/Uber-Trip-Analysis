
import pandas as pd
import numpy as np
import re

# Load main trip dataset
trips = pd.read_excel(
    r"D:\data analyst project\data\raw\Uber Trip Details.xlsx"
)

# Load location dataset
locations = pd.read_excel(
    r"D:\data analyst project\data\raw\Location Table.xlsx"
)

# Remove accidental spaces in column names
trips.columns = trips.columns.str.strip()
locations.columns = locations.columns.str.strip()

# Check column names
print("Trip columns:", trips.columns.tolist())
print("Location columns:", locations.columns.tolist())


# 2. Display basic information
print("UBER TRIP DATA")
print("Shape:", trips.shape)
print(trips.head())
print(trips.info())

print("\nLOCATION DATA")
print("Shape:", locations.shape)
print(locations.head())
print(locations.info())

# 3. Check missing values
print("\nMissing values in trips:")
print(trips.isnull().sum())

print("\nMissing values in locations:")
print(locations.isnull().sum())

# 4. Check duplicate records
print("\nDuplicate trip records:",
      trips.duplicated().sum())

print("Duplicate Trip IDs:",
      trips["Trip ID"].duplicated().sum())

# 5. Check unique values
print("\nVehicle types:")
print(trips["Vehicle"].value_counts())

print("\nPayment types:")
print(trips["Payment_type"].value_counts())

# 6. Check trip duration
trips["Trip Duration"] = (
    trips["Drop Off Time"] -
    trips["Pickup Time"]
).dt.total_seconds() / 60

print("\nTrip duration statistics:")
print(trips["Trip Duration"].describe())

print("\nZero duration trips:",
      (trips["Trip Duration"] == 0).sum())

# 7. Check location relationships
print("\nUnmatched pickup IDs:",
      (~trips["PULocationID"].isin(
          locations["LocationID"]
      )).sum())

print("\nUnmatched drop-off IDs:",
      (~trips["DOLocationID"].isin(
          locations["LocationID"]
      )).sum())
