from utils.reader import load_aliens
from services.classifier import classify
from utils.writer import write_output

def main():
    aliens = load_aliens("input.json")
    classes = classify(aliens)

    write_output("output/output.json", classes)
    print("output.json создан")

if __name__ == "__main__":
    main()
