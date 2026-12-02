def save_appointments(appointments, filename):
    with open(filename, "w") as f:
        for a in appointments:
            f.write(f"{a['patient']} {a['time']}\n")

appointments = [
    {"patient": "Rivera", "time": "9:30"},
    {"patient": "Chen", "time": "10:15"},
]

save_appointments(appointments, "appointments.txt")
print(f"Done: {appointments}")