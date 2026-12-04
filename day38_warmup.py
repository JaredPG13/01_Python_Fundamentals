def load_appointments(filename):
    appointments = []
    with open(filename, "r") as file:
        for line in file:
            try:
                line = line.strip()
                parts = line.rsplit(",", 1)
                patient = {"name": parts[0], "minutes": int(parts[1])}
                appointments.append(patient)
            except ValueError:
                print("Skipped bad line:", line)
            except IndexError:
                print("Skipped bad line:", line)
    return appointments


appointments = load_appointments("clinic_times.txt")
print(appointments)