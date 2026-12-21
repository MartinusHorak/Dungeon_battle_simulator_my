from typing import Tuple


class Entity:
    def __init__(self, name: str, coords: Tuple[int, int], hit_points: int) -> None:
        self.name = name
        self.coords = coords
        self.hit = hit_points

entity_1 = Entity("Martin", (2, -3), 100)
entity_2 = Entity("Pluemm", (5, 4), 80)

print(entity_1.name)
print(entity_1.coords)
print(entity_1.hit)

print(entity_2.name)
print(entity_2.coords)
print(entity_2.hit)