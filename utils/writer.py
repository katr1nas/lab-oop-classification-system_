import json

def write_output(path, data):
    """
    Сохраняет словарь классификации в JSON-файл.
    """
    # Преобразуем объекты Alien → dict
    output = {}

    for universe, aliens in data.items():
        output[universe] = [
            {
                "id": a.id,
                "isHumanoid": a.isHumanoid,
                "originPlanet": a.originPlanet,
                "age": a.age,
                "physicalTraits": a.physicalTraits,
            }
            for a in aliens
        ]

    with open(path, "w") as f:
        json.dump(output, f, indent=2)
