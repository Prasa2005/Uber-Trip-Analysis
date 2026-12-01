
# ==========================================
# UBER DATA ANALYSIS - VISUALIZATION
# ==========================================

import os
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sqlalchemy import create_engine, URL
from dotenv import load_dotenv


# 1. PROJECT PATHS
BASE_DIR = Path(__file__).resolve().parents[1]

load_dotenv(BASE_DIR / ".env")

OUTPUT_DIR = BASE_DIR / "visualization"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


# 2. DATABASE CONNECTION
password = os.getenv("DB_PASSWORD")

if not password:
    raise ValueError("DB_PASSWORD not found in .env file")

connection_url = URL.create(
    drivername="mysql+pymysql",
    username="root",
    password=password,
    host="localhost",
    port=3306,
    database="uber_analysis"
)

engine = create_engine(connection_url)


# 3. LOAD DATA
df = pd.read_sql(
    "SELECT * FROM trips_clean",
    engine
)

df["Pickup Time"] = pd.to_datetime(df["Pickup Time"])

# 4. VISUALIZATION SETTINGS
sns.set_theme(style="whitegrid")

print("Dataset loaded:", len(df), "trips")


# ==========================================
# CHART 1: HOURLY TRIP DEMAND
# ==========================================

df["pickup_hour"] = df["Pickup Time"].dt.hour

hourly_trips = df.groupby("pickup_hour").size()

plt.figure(figsize=(12, 6))

sns.lineplot(
    x=hourly_trips.index,
    y=hourly_trips.values,
    marker="o",
    linewidth=2
)

plt.title("Uber Trips by Hour", fontsize=16)
plt.xlabel("Hour of Day")
plt.ylabel("Total Trips")
plt.xticks(range(24))
plt.tight_layout()

plt.savefig(OUTPUT_DIR / "hourly_trips.png", dpi=300)
plt.close()


# ==========================================
# CHART 2: WEEKDAY VS WEEKEND
# ==========================================

df["day_type"] = df["Pickup Time"].dt.day_of_week.apply(
    lambda x: "Weekend" if x >= 5 else "Weekday"
)

day_analysis = (
    df.groupby("day_type")
    .size()
    .reindex(["Weekday", "Weekend"])
)

plt.figure(figsize=(8, 6))

sns.barplot(
    x=day_analysis.index,
    y=day_analysis.values
)

plt.title("Weekday vs Weekend Trips", fontsize=16)
plt.xlabel("Day Type")
plt.ylabel("Total Trips")
plt.tight_layout()

plt.savefig(OUTPUT_DIR / "weekday_analysis.png", dpi=300)
plt.close()


# ==========================================
# CHART 3: VEHICLE REVENUE
# ==========================================

vehicle_revenue = (
    df.groupby("Vehicle")["fare_amount"]
    .sum()
    .sort_values(ascending=False)
)

plt.figure(figsize=(10, 6))

sns.barplot(
    x=vehicle_revenue.values,
    y=vehicle_revenue.index
)

plt.title("Revenue by Vehicle Type", fontsize=16)
plt.xlabel("Total Fare Revenue")
plt.ylabel("Vehicle Type")
plt.tight_layout()

plt.savefig(OUTPUT_DIR / "vehicle_revenue.png", dpi=300)
plt.close()


# ==========================================
# CHART 4: PAYMENT DISTRIBUTION
# ==========================================

payment_counts = df["Payment_type"].value_counts()

plt.figure(figsize=(8, 8))

plt.pie(
    payment_counts.values,
    labels=payment_counts.index,
    autopct="%1.1f%%",
    startangle=90,
    wedgeprops={"width": 0.4}
)

plt.title("Uber Payment Distribution", fontsize=16)
plt.tight_layout()

plt.savefig(OUTPUT_DIR / "payment_distribution.png", dpi=300)
plt.close()


# ==========================================
# 5. BUSINESS INSIGHTS
# ==========================================

print("\n========== BUSINESS INSIGHTS ==========")

print(
    "Peak Demand Hour:",
    hourly_trips.idxmax()
)

print(
    "Highest Revenue Vehicle:",
    vehicle_revenue.idxmax()
)

print(
    "Most Used Payment Method:",
    payment_counts.idxmax()
)

print(
    "\nWeekday Trips:",
    day_analysis["Weekday"]
)

print(
    "Weekend Trips:",
    day_analysis["Weekend"]
)

print("\nAll charts saved successfully!")

engine.dispose()
