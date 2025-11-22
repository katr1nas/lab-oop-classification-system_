import json
from models.alien import Alien

def load_aliens(path):
    with open(path, "r") as f:
        data = json.load(f)

    aliens = []

    for entry in data:
        alien = Alien(
            id=entry["id"],
            isHumanoid=entry["isHumanoid"],
            originPlanet=entry["originPlanet"],
            age=entry["age"],
            physicalTraits=entry["physicalTraits"]
        )
        aliens.append(alien)

    return aliens

def main():
    aliens = load_aliens("input.json")

    # Тестируем вывод
    for a in aliens[:10]:  # первые 10
        print(a)

if __name__ == "__main__":
    main()
