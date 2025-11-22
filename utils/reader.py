import json
from models.alien import Alien

def load_aliens(path: str):
    with open(path, "r") as f:
        data = json.load(f)

    aliens = []
    for entry in data:
        aliens.append(
            Alien(
                id=entry.get("id"),
                isHumanoid=entry.get("isHumanoid"),
                originPlanet=entry.get("originPlanet"),
                age=entry.get("age"),
                physicalTraits=entry.get("physicalTraits"),
            )
        )
    return aliens
