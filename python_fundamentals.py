rides = [
    {"ride_id": 101, "driver": "Ram", "fare": 450, "status": "completed"},
    {"ride_id": 102, "driver": "Sita", "fare": 300, "status": "cancelled"},
    {"ride_id": 103, "driver": "Hari", "fare": 700, "status": "completed"},
    {"ride_id": 104, "driver": "Gita", "fare": 500, "status": "completed"},
]

def average_fare(ride_list):
    if not ride_list:
        return 0
    return sum(ride["fare"] for ride in ride_list) / len(ride_list)

print("All ride IDs:", [ride["ride_id"] for ride in rides])

completed = [ride for ride in rides if ride["status"] == "completed"]
print("Completed rides:", *completed, sep="\n")

print("Total completed fare:", sum(ride["fare"] for ride in completed))
print("Completed ride count:", len(completed))
print("Average fare (all rides):", average_fare(rides))
print("Rides above 400:", *[r for r in rides if r["fare"] > 400], sep="\n")