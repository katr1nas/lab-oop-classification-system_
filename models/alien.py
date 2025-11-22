class Alien:
    def __init__(self, 
                 id: int,
                 isHumanoid,
                 originPlanet,
                 age,
                 physicalTraits):
        
        self.id = id
        self.isHumanoid = isHumanoid
        self.originPlanet = originPlanet
        self.age = age
        self.physicalTraits = physicalTraits or []  # если null → пустой список

    def __repr__(self):
        return (f"Alien(id={self.id}, humanoid={self.isHumanoid}, "
                f"planet={self.originPlanet}, age={self.age}, "
                f"traits={self.physicalTraits})")
