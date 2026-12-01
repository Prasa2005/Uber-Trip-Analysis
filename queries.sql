
-- Create Uber Analysis Database

CREATE DATABASE uber_analysis;

-- Select the database

USE uber_analysis;

-- Verify database

SHOW DATABASES;

SELECT DATABASE();

USE uber_analysis;

CREATE TABLE trips (
    Trip_ID INT PRIMARY KEY,
    Pickup_Time DATETIME,
    Drop_Off_Time DATETIME,
    passenger_count INT,
    trip_distance DECIMAL(10,2),
    PULocationID INT,
    DOLocationID INT,
    fare_amount DECIMAL(10,2),
    Surge_Fee DECIMAL(10,2),
    Vehicle VARCHAR(50),
    Payment_type VARCHAR(50)
);

CREATE TABLE locations (
    LocationID INT PRIMARY KEY,
    Location VARCHAR(100),
    City VARCHAR(100)
);
select * from trips_clean;
select * from `locations_clean`;
USE uber_analysis;

SELECT COUNT(*) AS total_trips
FROM trips;

SELECT COUNT(*) AS total_locations
FROM locations;

SELECT * FROM trips LIMIT 5;

SELECT * FROM locations LIMIT 5;
SELECT COUNT(*) AS total_trips
FROM trips_clean;
SELECT COUNT(*) AS total_locations
FROM locations_clean;
SELECT
    COUNT(*) AS total_rows,
    SUM(`Trip_ID` IS NULL) AS missing_trip_ids,
    SUM(`Pickup_Time` IS NULL) AS missing_pickup_times,
    SUM(`Drop_Off_Time` IS NULL) AS missing_dropoff_times
FROM trips_clean;
SELECT
    `Trip ID`,
    COUNT(*) AS duplicate_count
FROM trips_clean
GROUP BY `Trip ID`
HAVING COUNT(*) > 1;

USE uber_analysis;

SELECT
    Vehicle,
    COUNT(*) AS total_trips
FROM trips_clean
GROUP BY Vehicle
ORDER BY total_trips DESC;

SELECT
    Payment_type,
    COUNT(*) AS total_trips
FROM trips_clean
GROUP BY Payment_type
ORDER BY total_trips DESC;


SELECT
    ROUND(AVG(fare_amount), 2) AS average_fare,
    ROUND(MIN(fare_amount), 2) AS minimum_fare,
    ROUND(MAX(fare_amount), 2) AS maximum_fare,
    ROUND(SUM(fare_amount), 2) AS total_revenue
FROM trips_clean;

SELECT
    ROUND(AVG(trip_distance), 2) AS average_distance,
    ROUND(MIN(trip_distance), 2) AS minimum_distance,
    ROUND(MAX(trip_distance), 2) AS maximum_distance,
    ROUND(SUM(trip_distance), 2) AS total_distance
FROM trips_clean;
SELECT
    HOUR(`Pickup Time`) AS pickup_hour,
    COUNT(*) AS total_trips
FROM trips_clean
GROUP BY HOUR(`Pickup Time`)
ORDER BY total_trips DESC;
SELECT
    DAYNAME(`Pickup Time`) AS pickup_day,
    COUNT(*) AS total_trips
FROM trips_clean
GROUP BY DAYNAME(`Pickup Time`)
ORDER BY total_trips DESC;
SELECT
    CASE
        WHEN DAYOFWEEK(`Pickup Time`) IN (1, 7)
        THEN 'Weekend'
        ELSE 'Weekday'
    END AS day_type,
    COUNT(*) AS total_trips
FROM trips_clean
GROUP BY day_type
ORDER BY total_trips DESC;
SELECT
    MONTHNAME(`Pickup Time`) AS pickup_month,
    COUNT(*) AS total_trips
FROM trips_clean
GROUP BY
    MONTH(`Pickup Time`),
    MONTHNAME(`Pickup Time`)
ORDER BY
    MONTH(`Pickup Time`);
    USE uber_analysis;

SELECT
    PULocationID,
    COUNT(*) AS total_pickups
FROM trips_clean
GROUP BY PULocationID
ORDER BY total_pickups DESC
LIMIT 10;
SELECT
    DOLocationID,
    COUNT(*) AS total_dropoffs
FROM trips_clean
GROUP BY DOLocationID
ORDER BY total_dropoffs DESC
LIMIT 10;
SELECT
    Vehicle,
    COUNT(*) AS total_trips,
    ROUND(AVG(fare_amount), 2) AS average_fare,
    ROUND(SUM(fare_amount), 2) AS total_revenue
FROM trips_clean
GROUP BY Vehicle
ORDER BY average_fare DESC;
SELECT
    Payment_type,
    COUNT(*) AS total_trips,
    ROUND(
        COUNT(*) * 100.0 / (SELECT COUNT(*) FROM trips_clean),
        2
    ) AS percentage
FROM trips_clean
GROUP BY Payment_type
ORDER BY total_trips DESC;