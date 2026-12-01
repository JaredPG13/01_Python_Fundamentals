drinks = [
    {"name": "Matcha", "price": 5.5},
    {"name": "Cold brew", "price": 4.5},
    {"name": "Mocha latte", "price": 6.5},
]

def save_drinks(drink_list, filename):
    with open(filename, "w") as f:
        for drink in drink_list:
            f.write(f"{drink['name']} {drink['price']}\n")

def load_drinks(filename):
    items = []
    try:
        with open(filename, "r") as f:
            for line in f:
                parts = line.strip().rsplit(" ", 1)
                item = {'name': parts[0], 'price': float(parts[1])}
                items.append(item)
    except FileNotFoundError:
        print("No drinks file.")
        return []
    return items

def log_drink(name, price, filename):
    with open(filename, "a") as f:
        f.write(f"{name} {price}\n")


save_drinks(drinks, "drinks.txt")
print(drinks)
loaded = load_drinks("drinks.txt")
print(loaded)

log_drink("Iced chai", 5.0, "drinks_log.txt")
log_drink("Hot cocoa", 3.75, "drinks_log.txt")

logged = load_drinks("drinks_log.txt")
print(logged)