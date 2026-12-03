def membership_cost(monthly_fee, months):
    return monthly_fee * months

cost = membership_cost(30, 6)
print(f"Total for this member: {cost}")

def load_flowers(filename):
    flowers = []
    try:
        with open(filename, "r") as f:
            for line in f:
                try:
                    line = line.strip()
                    parts = line.rsplit(" ", 1)
                    name = parts[0]
                    count = int(parts[1])
                    flowers.append({"name": name, "count": count})
                except ValueError:
                    print("Skipped bad line:", line)
                except IndexError:
                    print("Skipped bad line:", line)
    except FileNotFoundError:
        print("No file found")
    return flowers


stock = load_flowers("bad_flowers.txt")
print(stock)