def load_items(filename):
    items = []
    try:
        with open(filename, "r") as file:
            for line in file:
                try:
                    line = line.strip()
                    parts = line.rsplit(" ", 1)
                    item = parts[0]
                    qty = int(parts[1])
                    items.append({"item": item, "qty": qty})
                except ValueError:
                    print("Skipped bad line:", line)
                except IndexError:
                    print("Skipped bad line:", line)
    except FileNotFoundError:
        print("No file found")
    return items

loaded = load_items("bad_hardware.txt")
print(loaded)