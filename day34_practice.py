def save_washes(wash_list, filename):
    with open(filename, "w") as f:
        for wash in wash_list:
            f.write(f"{wash['name']} {wash['price']}\n")

def load_washes(filename):
    washes = []
    try:
        with open(filename, "r") as f:
            for line in f:
                parts = line.strip().split()
                wash = {'name': parts[0], 'price': float(parts[1])}
                washes.append(wash)
    except FileNotFoundError:
        print("No wash file yet.")
        return []
    return washes

menu = [
    {'name': 'Basic', 'price': 10.0},
    {'name': 'Deluxe', 'price': 18.5},
    {'name': 'Premium', 'price': 25.0},
]

save_washes(menu, "washes.txt")
loaded = load_washes("washes.txt")
print(loaded)


def log_wash(name, price, filename):
    with open(filename, "a") as f:
        f.write(f"{name} {price}\n")


log_wash("Deluxe", 18.5, "wash_log.txt")
log_wash("Basic", 10.0, "wash_log.txt")