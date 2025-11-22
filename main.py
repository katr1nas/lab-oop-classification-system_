from utils.reader import load_aliens
from utils.writer import write_output
from services.classifier import classify

def main():
    aliens = load_aliens("input.json")
    universe_map = classify(aliens)

    print("Classification Report:\n")
    for universe, members in universe_map.items():
        print(f"{universe}: {len(members)}")

    write_output("output/output.json", universe_map)
    print("\noutput.json создан")

if __name__ == "__main__":
    main()
