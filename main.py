from utils.reader import load_aliens
from utils.test_utils import print_ids, print_even_ids, print_by_planet

def main():
    aliens = load_aliens("input.json")

    print("Loaded:", len(aliens))

    print_ids(aliens)
    print_even_ids(aliens)
    print_by_planet(aliens, "EARTH")

if __name__ == "__main__":
    main()
