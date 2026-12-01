
import pandas as pd
import numpy as np

# Load datasets
trips = pd.read_excel(
    r"D:\Uber_trip_analysis\data\raw\Uber Trip Details.xlsx"
)

locations = pd.read_excel(
    r"D:\Uber_trip_analysis\data\raw\Location Table.xlsx"
)

print("Datasets loaded successfully!")

# Remove extra spaces from column names
trips.columns = trips.columns.str.strip()
locations.columns = locations.columns.str.strip()

# Create a copy for cleaning
trips_clean = trips.copy()
locations_clean = locations.copy()

print("Original trip records:", len(trips_clean))
print("Original location records:", len(locations_clean))

# Check missing values
print("\nMissing Values in Trips")
print(trips_clean.isnull().sum())

print("\nMissing Values in Locations")
print(locations_clean.isnull().sum())
# Display rows containing missing values
missing_locations = locations_clean[
    locations_clean.isnull().any(axis=1)
]

print("\nMissing location records:")
print(missing_locations)
# Step 3: Inspect missing location records

print("\nMissing Location Records:")
print(locations_clean[locations_clean.isnull().any(axis=1)])

# Check duplicate location IDs
print("\nDuplicate Location IDs:")
print(locations_clean["LocationID"].duplicated().sum())
# Check trips using missing location IDs

missing_ids = locations_clean.loc[
    locations_clean["Location"].isna() |
    locations_clean["City"].isna(),
    "LocationID"
]

print("\nMissing Location IDs:")
print(missing_ids)

# Check pickup locations
print("\nTrips with missing pickup locations:")

print(
    trips_clean[
        trips_clean["PULocationID"].isin(missing_ids)
    ].shape
)

# Check drop-off locations
print("\nTrips with missing drop-off locations:")

print(
    trips_clean[
        trips_clean["DOLocationID"].isin(missing_ids)
    ].shape
)
# Handle missing location values

locations_clean["Location"] = (
    locations_clean["Location"].fillna("Unknown")
)

locations_clean["City"] = (
    locations_clean["City"].fillna("Unknown")
)

print("\nAfter handling missing values:")
print(locations_clean.isnull().sum())
# Save cleaned datasets

import os

os.makedirs(
    r"D:\data analyst project\data\processed",
    exist_ok=True
)

trips_clean.to_csv(
    r"D:\data analyst project\data\processed\trips_clean.csv",
    index=False
)

locations_clean.to_csv(
    r"D:\data analyst project\data\processed\locations_clean.csv",
    index=False
)

print("Cleaned datasets saved successfully!")
