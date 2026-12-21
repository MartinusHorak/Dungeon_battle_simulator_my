# dungeon_battle_simulator_my.py
from typing import Tuple


class Entity:
    def __init__(self, name: str, coords: Tuple[int, int], hit_points: int) -> None:
        self.name = name
        self.coords = coords
        self.hit_points = hit_points

    def take_damage(self, damage_amount):
        raise NotImplementedError("This method is abstract.")

    def is_alive(self) -> bool:
        return self.hit_points > 0

    def get_distance(self, other_coordinates: Tuple[int, int]) -> int:
        # self.other_coordinates = other_coordinates -> nevytváří se protože bych tím vytvořil nový atribut objektu, který není potřeba
        return abs(other_coordinates[0] - self.coords[0]) + abs(other_coordinates[1] - self.coords[1])

    # Metoda rozbalení n-tice (Tuple unpacking) 
    #def get_distance(self, other_coords: Tuple[int, int]) -> int:
        #x1, y1 = self.coords
        #x2, y2 = other_coords
        #return abs(x2 - x1) + abs(y2 - y1)

class Rock(Entity):
    def take_damage(self, damage_amount: int) -> None:
        if damage_amount >= 10:
            self.hit_points -= 1

class Furniture(Entity):
    def take_damage(self, damage_amount):
        self.hit_points -= damage_amount

entity_1 = Entity("Martin", (2, -3), 100)
entity_2 = Entity("Pluemm", (5, 4), 80)

rock = Rock("Rocky", (0, 1), 5)
table = Furniture("Table", (1, 0), 3)

# Initialization tests
assert entity_1.name == "Martin"
assert entity_1.coords == (2, -3)
assert entity_1.hit_points == 100

assert entity_2.name == "Pluemm"
assert entity_2.coords == (5, 4)
assert entity_2.hit_points == 80

# Distance tests
assert entity_1.get_distance(entity_2.coords) == 10
assert entity_2.get_distance(entity_1.coords) == 10
assert entity_1.get_distance((2, -3)) == 0
assert entity_1.get_distance((0, 0)) == 5

# Alive tests
assert entity_1.is_alive()

entity_1.hit_points = 1
assert entity_1.is_alive()

entity_1.hit_points = 0
assert not entity_1.is_alive()

entity_1.hit_points = -5
assert not entity_1.is_alive()

# Restore initial state
entity_1.hit_points = 100

print("All tests PASSED!")

# Rock tests
rock = Rock("Rocky", (0, 1), 5)

assert rock.name == "Rocky"
assert rock.coords == (0, 1)
assert rock.hit_points == 5
assert rock.is_alive()
assert rock.get_distance((0, 0)) == 1

rock.take_damage(9)
assert rock.hit_points == 5

rock.take_damage(10)
assert rock.hit_points == 4

rock.take_damage(100)
assert rock.hit_points == 3

print("Rock tests PASSED!")