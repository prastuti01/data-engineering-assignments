from datetime import datetime
from getpass import getpass
import psycopg2

TEST_ID = 999999

def get_all_rides(cursor):
    cursor.execute("SELECT ride_id, driver_name, fare_amount, ride_status FROM rides ORDER BY ride_id")
    return cursor.fetchall()

def get_completed_rides(cursor):
    cursor.execute(
        "SELECT ride_id, driver_name, fare_amount FROM rides WHERE ride_status = %s ORDER BY ride_id",
        ("completed",))
    return cursor.fetchall()

def get_ride(cursor, ride_id):
    cursor.execute("SELECT ride_id, driver_name, fare_amount FROM rides WHERE ride_id = %s", (ride_id,))
    return cursor.fetchone()

def insert_ride(cursor):
    cursor.execute(
        "INSERT INTO rides (ride_id, driver_name, pickup_city, dropoff_city, fare_amount, ride_status, requested_at) "
        "VALUES (%s, %s, %s, %s, %s, %s, %s)",
        (TEST_ID, "Test Driver", "Kathmandu", "Lalitpur", 450, "completed", datetime.now()))

def update_fare(cursor, ride_id, fare):
    cursor.execute("UPDATE rides SET fare_amount = %s WHERE ride_id = %s", (fare, ride_id))

def delete_ride(cursor, ride_id):
    cursor.execute("DELETE FROM rides WHERE ride_id = %s", (ride_id,))

conn = None
try:
    conn = psycopg2.connect(host="localhost", port=5432, database="rides_booking",
                            user="postgres", password=getpass("Password: "))
    with conn.cursor() as cursor:
        all_rides = get_all_rides(cursor)
        print("Total rides:", len(all_rides))
        print("First 5:", *all_rides[:5], sep="\n")

        completed = get_completed_rides(cursor)
        print("Completed rides:", len(completed))
        print("First 5:", *completed[:5], sep="\n")

        insert_ride(cursor)
        conn.commit()
        print("Inserted:", get_ride(cursor, TEST_ID))

        update_fare(cursor, TEST_ID, 550)
        conn.commit()
        print("Updated:", get_ride(cursor, TEST_ID))

        delete_ride(cursor, TEST_ID)
        conn.commit()
        print("After delete:", get_ride(cursor, TEST_ID))
except psycopg2.Error as error:
    if conn:
        conn.rollback()
    print("Database error:", error)
finally:
    if conn:
        conn.close()
        print("Connection closed.")