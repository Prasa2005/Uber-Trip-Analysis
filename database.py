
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

# Fetch data
query = "SELECT * FROM trips_clean"

df = pd.read_sql(query, engine)

print(df.head())

print("\nDatabase connected successfully!")
print("Total rows:", len(df))
