today = [
    {"dog_name": "Biscuit", "weight": 24.5},
    {"dog_name": "Pepper", "weight": 12.0},
]

def save_dogs(dog_list, filename):
    with open(filename, "w") as f:
        for dog in dog_list:
            f.write(f"{dog['dog_name']} {dog['weight']}\n")

save_dogs(today, "dogs.txt")
