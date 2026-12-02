def save_bins(bins, filename):
    with open(filename, "w") as f:
        for b in bins:
            f.write(f"{b['item']} {b['count']}\n")

def load_bins(filename):
    bins = []
    try:
        with open(filename, "r") as f:
            for line in f:
                try:
                    parts = line.rsplit(" ", 1)
                    item = parts[0]
                    count = int(parts[1])
                    bins.append({"item": item, "count": count})
                except ValueError:
                    print("Skipped bad line:", line)
                except IndexError:
                    print("Skipped bad line:", line)
    except FileNotFoundError:
        print("No file found")
    return bins

save_bins([{"item": "Box tape", "count": 40}, {"item": "Pallet wrap", "count": 12}], "bins.txt")
save_bins([{"item": "Label printer", "count": 2}], "returns.txt")

print(load_bins("returns.txt"))
                
bad = load_bins("bad_bins.txt")
print(bad)   