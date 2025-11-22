def print_ids(aliens):
    print("All IDs:")
    for a in aliens:
        print(a.id)


def print_even_ids(aliens):
    print("Even IDs:")
    for a in aliens:
        if a.id % 2 == 0:
            print(a.id)


def print_by_planet(aliens, planet):
    print(f"Aliens from {planet}:")
    for a in aliens:
        if a.originPlanet == planet:
            print(a)
