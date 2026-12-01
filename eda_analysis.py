
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Load cleaned datasets

trips = pd.read_csv(
    r"D:\data analyst project\data\processed\trips_clean.csv"
)

locations = pd.read_csv(
    r"D:\data analyst project\data\processed\locations_clean.csv"
)

print("EDA DATA LOADED SUCCESSFULLY!")

# Dataset overview

print("\nTrip Dataset Shape:")
print(trips.shape)

print("\nFirst 5 Records:")
print(trips.head())

print("\nDataset Information:")
print(trips.info())

print("\nStatistical Summary:")
print(trips.describe())

print("\nTotal Revenue:")
print(trips["fare_amount"].sum())
# Convert time columns into datetime
trips["Pickup Time"] = pd.to_datetime(trips["Pickup Time"])
trips["Drop Off Time"] = pd.to_datetime(trips["Drop Off Time"])

# Calculate trip duration
trips["Trip Duration"] = (
    trips["Drop Off Time"] - trips["Pickup Time"]
).dt.total_seconds() / 60

# Extract time features
trips["Pickup Hour"] = trips["Pickup Time"].dt.hour

trips["Pickup Day"] = trips["Pickup Time"].dt.day_name()

trips["Pickup Month"] = trips["Pickup Time"].dt.month

# Calculate total revenue
trips["Total Revenue"] = (
    trips["fare_amount"] + trips["Surge Fee"]
)

print("\nFeature Engineering Completed!")

print(trips[[
    "Trip ID",
    "Trip Duration",
    "Pickup Hour",
    "Pickup Day",
    "Pickup Month",
    "Total Revenue"
]].head())
print("\nREVENUE VERIFICATION")

print("Total Fare:")
print(trips["fare_amount"].sum())

print("\nTotal Surge Fee:")
print(trips["Surge Fee"].sum())

print("\nTotal Fare + Surge:")
print(
    (trips["fare_amount"] + trips["Surge Fee"]).sum()
)

print("\nTotal Trips:")
print(len(trips))

print("\nAverage Trip Distance:")
print(trips["trip_distance"].mean())

print("\nAverage Trip Duration:")
print(trips["Trip Duration"].mean())

# ==================================
# EXPLORATORY DATA ANALYSIS
# ==================================

# 1. Revenue by Vehicle
print("\nRevenue by Vehicle:")

vehicle_revenue = trips.groupby("Vehicle")["Total Revenue"].sum().sort_values(
    ascending=False
)

print(vehicle_revenue)


# 2. Popular Payment Methods
print("\nPayment Method Count:")

payment_count = trips["Payment_type"].value_counts()

print(payment_count)


# 3. Trips by Pickup Hour
print("\nTrips by Hour:")

hourly_trips = trips["Pickup Hour"].value_counts().sort_index()

print(hourly_trips)


# 4. Trips by Day
print("\nTrips by Day:")

daily_trips = trips["Pickup Day"].value_counts()

print(daily_trips)


# 5. Average Trip Distance
print("\nAverage Trip Distance:")

print(trips["trip_distance"].mean())


# 6. Average Trip Duration
print("\nAverage Trip Duration:")

print(trips["Trip Duration"].mean())


# 7. Average Fare by Vehicle
print("\nAverage Fare by Vehicle:")

average_fare = trips.groupby("Vehicle")["fare_amount"].mean()

print(average_fare)
