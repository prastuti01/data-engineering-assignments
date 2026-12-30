# data-engineering-assignments

# Assignment 1: SQL optimization

I replaced SELECT * with only the required columns (ride_id, driver_name,
fare_amount) and created an index on pickup_city.

| Before index | After index |
| Plan node | Seq Scan | Seq Scan |
| Execution time | 0.262 ms | 0.045 ms |

### Why PostgreSQL still chose a sequential scan
The rides table has only 100 rows, so reading the whole table is cheaper than
looking up the index and then fetching the matching rows. The plan and its
estimated cost (0.00..3.25) did not change, so the faster time is not caused by
the index. It is most likely due to caching.
