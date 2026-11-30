def save_bikes(bike_list, filename):
    with open(filename, "w") as f:
        for bike in bike_list:
            f.write(f"{bike['name']} {bike['rate']}\n")

def load_bikes(filename):
    bikes = []
    try:
        with open(filename, "r") as f:
            for line in f:
                parts = line.strip().split()
                bike = {'name': parts[0], 'rate': float(parts[1])}
                bikes.append(bike)
    except FileNotFoundError:
        print("No bike file yet.")
        return []
    return bikes

def log_rental(name, hours, filename):
    with open(filename, "a") as f:
        f.write(f"{name} {hours}\n")

fleet = [
    {"name": "Cruiser", "rate": 8.0},
    {"name": "Mountain", "rate": 12.5},
    {"name": "Tandem", "rate": 15.0},
]

save_bikes(fleet, "bikes.txt")
loaded = load_bikes("bikes.txt")
print(loaded)
print(load_bikes("shop.txt"))

log_rental("Cruiser", 2.0, "rentals.txt")
log_rental("Tandem", 3.5, "rentals.txt")

