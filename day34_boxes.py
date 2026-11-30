def save_boxes(box_list, filename):
    with open(filename, "w") as f:
        for box in box_list:
            f.write(f"{box['label']} {box['weight']}\n")

def load_boxes(filename):
    boxes = []
    try:
        with open(filename, "r") as f:
            for line in f:
                parts = line.strip().split()
                box = {'label': parts[0], 'weight': float(parts[1])}
                boxes.append(box)
    except FileNotFoundError:
        print("No box file yet.")
        return []
    return boxes


truck = [
    {'label': 'Kitchen', 'weight': 22.5},
    {'label': 'Books', 'weight': 30.0},
    {'label': 'Bedroom', 'weight': 15.5},
]

save_boxes(truck, "boxes.txt")
loaded = load_boxes("boxes.txt")
print(loaded)
print(load_boxes("garage.txt"))


def log_box(label, weight, filename):
    with open(filename, "a") as f:
        f.write(f"{label} {weight}\n")

log_box("Lamp", 5.5, "box_log.txt")
log_box("Desk", 40.0, "box_log.txt")