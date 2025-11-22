def classify(aliens):
    universes = {}

    for alien in aliens:
        planet = alien.originPlanet

        # null → отправляем в UNKNOWN
        if planet is None:
            planet = "UNKNOWN"

        if planet not in universes:
            universes[planet] = []

        universes[planet].append(alien)

    return universes
