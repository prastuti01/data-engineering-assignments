-- Original query
SELECT * FROM rides WHERE pickup_city = 'Kathmandu';

-- Before indexing
EXPLAIN ANALYZE
SELECT ride_id, driver_name, fare_amount FROM rides WHERE pickup_city = 'Kathmandu';

-- Creating index on city
CREATE INDEX idx_rides_pickup_city ON rides (pickup_city);
ANALYZE rides;

-- After indexing
EXPLAIN ANALYZE
SELECT ride_id, driver_name, fare_amount FROM rides WHERE pickup_city = 'Kathmandu';
