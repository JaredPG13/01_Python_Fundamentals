parts = [
    {"name": "Filter", "qty": 12},
    {"name": "Wiper", "qty": 8},
    {"name": "Battery", "qty": 3},
]

def save_parts(part_list, filename):
    with open(filename, "w") as f:
        for part in part_list:
            f.write(f"{part['name']} {part['qty']}\n")


def load_parts(filename):
    items = []
    try:
        with open(filename, "r") as f:
            for line in f:
                pieces = line.strip().split()
                item = {'name': pieces[0], 'qty': int(pieces[1])}
                items.append(item)
    except FileNotFoundError:
        print("No parts file yet.")
        return []
    return items


def log_part(name, qty, filename):
    with open(filename, "a") as f:
        f.write(f"{name} {qty}\n")


save_parts(parts, "parts.txt")
print(parts)
loaded = load_parts("parts.txt")
print(loaded)
print(load_parts("nothing.txt"))

log_part("Fuse", 10, "parts_log.txt")
log_part("Coolant", 5, "parts_log.txt")
