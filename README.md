# data-engineering-assignments

# Assignment 1: SQL optimization

I replaced SELECT * with only the required columns (ride_id, driver_name,
fare_amount) and created an index on pickup_city.

<img width="1051" height="807" alt="select_all" src="https://github.com/user-attachments/assets/7c5f57b9-aacd-4e10-8ea7-fb330d2d7408" />

<img width="618" height="560" alt="before_index" src="https://github.com/user-attachments/assets/e286c94f-7467-454c-84ab-284610e9d221" />

<img width="615" height="466" alt="create_index" src="https://github.com/user-attachments/assets/7089f38a-aff2-482b-acfd-36e798a7eef3" />

<img width="600" height="623" alt="after_index" src="https://github.com/user-attachments/assets/1d6c8037-4d64-4199-bd43-b47780812a28" />


| Before index | After index |
| Plan node | Seq Scan | Seq Scan |
| Execution time | 0.262 ms | 0.045 ms |


### Why PostgreSQL still chose a sequential scan?
The rides table has only 100 rows, so reading the whole table is cheaper than
looking up the index and then fetching the matching rows. The plan and its
estimated cost (0.00..3.25) did not change, so the faster time is not caused by
the index. It is most likely due to caching.
