def load_orders(filename):
    orders = []
    try:
        with open(filename, "r") as file:
            for line in file:
                try:
                    parts = line.rsplit(" ", 1)
                    name = parts[0]
                    qty = int(parts[1])
                    orders.append({"name": name, "qty": qty})
                except ValueError:
                    print("Skipped bad line:", line)
                except IndexError:
                    print("Skipped bad line:", line)
    except FileNotFoundError:
        print("No file found")
    return orders
              
loaded = load_orders("truck.txt")
print(loaded)
