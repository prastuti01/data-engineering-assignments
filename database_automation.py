from getpass import getpass
import psycopg2

TEST_ID = 999999

def run_query(cursor, query, values=None):
    """Run a query and return all resulting rows."""
    cursor.execute(query, values)
    return cursor.fetchall()

def get_all_rides(cursor):
    return run_query(cursor, "SELECT ride_id, driver_name, fare_amount FROM rides ORDER BY ride_id")

def get_completed_rides(cursor):
    return run_query(cursor,
        "SELECT ride_id, driver_name, fare_amount FROM rides WHERE ride_status = %s ORDER BY ride_id",
        ("completed",))

def insert_ride(cursor, ride_id, driver, fare):
    return run_query(cursor,
        "INSERT INTO rides (ride_id, driver_name, fare_amount, ride_status) "
        "VALUES (%s, %s, %s, %s) RETURNING ride_id, driver_name, fare_amount",
        (ride_id, driver, fare, "completed"))

def update_fare(cursor, ride_id, fare):
    return run_query(cursor,
        "UPDATE rides SET fare_amount = %s WHERE ride_id = %s RETURNING ride_id, fare_amount",
        (fare, ride_id))

def delete_ride(cursor, ride_id):
    cursor.execute("DELETE FROM rides WHERE ride_id = %s", (ride_id,))
    return cursor.rowcount

def main():
    conn = None
    try:
        conn = psycopg2.connect(host="localhost", port=5432, database="rides_booking",
                                user="postgres", password=getpass("Password: "))
        with conn.cursor() as cursor:
            print("Total rides:", len(get_all_rides(cursor)))
            print("Completed rides:", len(get_completed_rides(cursor)))
            print("Inserted:", insert_ride(cursor, TEST_ID, "Test Driver", 450))
            print("Updated:", update_fare(cursor, TEST_ID, 550))
            print("Rows deleted:", delete_ride(cursor, TEST_ID))
            conn.commit()
    except psycopg2.Error as error:
        if conn:
            conn.rollback()
        print("Database error:", error)
    finally:
        if conn:
            conn.close()
            print("Connection closed.")

if __name__ == "__main__":
    main()