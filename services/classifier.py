def classify_one(a):
    # PRIMARY classification by planet
    planet = a.originPlanet
    traits = a.physicalTraits or []
    humanoid = a.isHumanoid

    # ========= PRIMARY BY PLANET =========

    # STAR WARS
    if planet in ["KASHYYYK", "ENDOR"] and humanoid is False:
        return "Star Wars"

    # MARVEL
    if planet == "ASGARD" and humanoid is True:
        return "Marvel"

    # HITCHHIKER
    if planet in ["BETELGEUSE", "VOGSPHERE"]:
        return "Hitchhiker"

    # LORD OF THE RINGS
    if planet == "EARTH" and humanoid is True:
        return "Lord of the rings"

    # ========= SECONDARY TRAIT MATCHING (only if planet is NULL) =========
    if planet is None:

        # STAR WARS (traits)
        if humanoid is False and any(t in traits for t in ["HAIRY", "TALL", "SHORT"]):
            return "Star Wars"

        # MARVEL (traits)
        if humanoid is True and any(t in traits for t in ["BLONDE", "TALL"]):
            return "Marvel"

        # HITCHHIKER (traits)
        if any(t in traits for t in ["EXTRA_HEAD", "EXTRA_ARMS", "GREEN", "BULKY"]):
            return "Hitchhiker"

        # LORD OF THE RINGS (traits)
        if humanoid is True and any(t in traits for t in ["BLONDE", "POINTY_EARS", "SHORT", "BULKY"]):
            return "Lord of the rings"

    # ========= IF NO MATCH =========
    return "Undefined"


def classify(all_aliens):
    result = {
        "Star Wars": [],
        "Marvel": [],
        "Hitchhiker": [],
        "Lord of the rings": [],
        "Undefined": []
    }

    for alien in all_aliens:
        universe = classify_one(alien)
        result[universe].append(alien)

    return result
