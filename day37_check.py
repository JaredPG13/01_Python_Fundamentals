def load_beans(filename):
    beans = []
    try:
        with open(filename, "r") as f:
            for line in f:
                try:
                    line = line.strip()
                    parts = line.rsplit(" ", 1)
                    origin = parts[0]
                    bags = int(parts[1])
                    beans.append({"origin": origin, "bags": bags})
                except ValueError:
                    print("Skipped bad line:", line)
                except IndexError:
                    print("Skipped bad line:", line)
    except FileNotFoundError:
        print("No file found")
    return beans


stock = load_beans("beans.txt")
print(stock)
                    