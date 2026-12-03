def load_books(filename):
    books = []
    try:
        with open(filename, "r") as file:
            for line in file:
                try:
                    line = line.strip()
                    parts = line.rsplit(" ", 1)
                    title = parts[0]
                    copies = int(parts[1])
                    books.append({"title": title, "copies": copies})
                except ValueError:
                    print("Skipped bad line:", line)
                except IndexError:
                    print("Skipped bad line:", line)
    except FileNotFoundError:
        print("No file found")
    return books

loaded = load_books("bad_library.txt")
print(loaded)
load_missing = load_books("missing.txt")
print(load_missing)