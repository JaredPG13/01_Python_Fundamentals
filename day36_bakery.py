def save_items(items, filename):
    with open(filename, "w") as file:
        for item in items:
            file.write(f"{item['name']} {item['price']}\n")

def load_items(filename):
    bakery_items = []
    try:
        with open(filename, "r") as file:
            for line in file:
                try:
                    parts = line.rsplit(" ", 1)
                    name = parts[0]
                    price = float(parts[1])
                    bakery_items.append({"name": name, "price": price})
                except ValueError:
                    print("Skipped bad line:", line)
                except IndexError:
                    print("Skipped bad line:", line)
    except FileNotFoundError:
        print("No file found.")
    return bakery_items

bakery_items = [
    {"name": "Sourdough loaf", "price": 7.5},
    {"name": "Croissant", "price": 3.25},
    {"name": "Blueberry muffin", "price": 2.75},
]

save_items(bakery_items, "bakery.txt")
print("Saved bakery.txt")
loaded = load_items("bakery.txt")
print(loaded)
bad = load_items("bad_bakery.txt")
print(bad)
load_missing = load_items("missing.txt")
print(load_missing)
