def save_bouquets(bouquet_list, filename):
    with open(filename, "w") as f:
        for b in bouquet_list:
            f.write(f"{b['name']} {b['price']}\n")

bouquets = [
    {"name": "Roses", "price": 45.0},
    {"name": "Tulips", "price": 30.0},
]

save_bouquets(bouquets, "bouquets.txt")
print(f"Saved: {bouquets}")

def log_sale(name, price, filename):
    with open(filename, "a") as f:
        f.write(f"{name} {price}\n")

log_sale("Lilies", 38.0, "sales.txt")
log_sale("Daisies", 22.5, "sales.txt")