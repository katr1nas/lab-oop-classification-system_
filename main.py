from utils.reader import load_aliens
from services.classifier import classify

def main():
    aliens = load_aliens("input.json")
    classes = classify(aliens)

    print("Classification results:")
    for universe, members in classes.items():
        print(f"{universe}: {len(members)} aliens")

if __name__ == "__main__":
    main()

