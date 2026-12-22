# dungeon_battle_simulator_my.py
from typing import Tuple


class Entity:
    def __init__(self, name: str, coords: Tuple[int, int], hit_points: int) -> None:
        self.name = name
        self.coords = coords
        self.hit_points = hit_points

    def take_damage(self, damage_amount: int) -> None:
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
    def take_damage(self, damage_amount: int) -> None: # Polymorfismus: stejná operace má různé chování podle konkrétího objektu
        if damage_amount >= 10:
            self.hit_points -= 1

class Furniture(Entity):
    def take_damage(self, damage_amount: int) -> None:
        self.hit_points -= damage_amount

class LivingEntity(Entity):
    def __init__(self, name: str, coords: Tuple[int, int], hit_points: int, level: int, damage: int, attack_range: int) -> None:
        super().__init__(name, coords, hit_points)
        self.level = level
        self.damage = damage
        self.attack_range = attack_range

    def level_up(self) -> None:
        self.level += 1

    def take_damage(self, damage_amount: int) -> None:
        self.hit_points -= damage_amount

    def hit(self, other_entity: Entity) -> None:
        raise NotImplementedError("This method is abstract.")

    def move(self, vector: Tuple[int, int]) -> None:
        x, y = self.coords
        dx, dy = vector

        self.coords = (x + dx, y + dy)

    def in_range(self, other_entity: Entity) -> bool:
        return self.attack_range >= self.get_distance(other_entity.coords)


class Warrior(LivingEntity):
    def hit(self, other_entity: Entity) -> None:
        if self.in_range(other_entity):
            other_entity.take_damage(self.damage)

    def take_damage(self, damage_amount: int) -> None:
        if damage_amount > self.level:
            super().take_damage(damage_amount - self.level)

    def level_up(self) -> None:
        super().level_up()
        self.damage += 1
        self.hit_points +=2


class Archer(LivingEntity):
    def hit(self, other_entity: Entity) -> None:
        if self.in_range(other_entity):
            other_entity.take_damage(self.damage)

    def level_up(self) -> None:
        super().level_up()
        self.damage += 2
        self.hit_points += 1
    

entity_1 = Entity("Martin", (2, -3), 100)
entity_2 = Entity("Pluemm", (5, 4), 80)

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

print("Entity tests PASSED!")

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

# Table tests
table = Furniture("Table", (1, 0), 15)
assert table.name == "Table"
assert table.coords == (1, 0)
assert table.hit_points == 15
assert table.is_alive()
assert table.get_distance((0, 0)) == 1

table.take_damage(9)
assert table.hit_points == 6

table.take_damage(6)
assert table.hit_points == 0

assert not table.is_alive() # Toto si zapamatovat. Je to objekt a metoda. musí být () na konci metody

print("Table tests PASSED!")

# LivingEntity tests
tim = LivingEntity("Tim", (-1, 0), 3, 1, 1, 1)

# Initialization
assert tim.name == "Tim"
assert tim.coords == (-1, 0)
assert tim.hit_points == 3
assert tim.level == 1
assert tim.damage == 1
assert tim.attack_range == 1

# Inheritance
assert isinstance(tim, Entity)
assert isinstance(tim, LivingEntity)
assert tim.is_alive()

# Level up
tim.level_up()
assert tim.level == 2

# Damage
tim.take_damage(1)
assert tim.hit_points == 2
assert tim.is_alive()

# Movement
tim.move((2, 3))
assert tim.coords == (1, 3)

tim.move((-2, -3))
assert tim.coords == (-1, 0)

tim.move((0, 0))
assert tim.coords == (-1, 0)

# Attack range
target = Entity("Target", (0, 0), 10)
assert tim.in_range(target)

tim.move((0, -1))
assert not tim.in_range(target)

tim.move((1, 1))
assert tim.in_range(target)

print("LivingEntity tests PASSED!")

# Warrior tests
warrior = Warrior("William Wallace", (1, 1), 20, 5, 8, 2)

assert isinstance(warrior, Entity)
assert isinstance(warrior, LivingEntity)
assert isinstance(warrior, Warrior)

# Level up
warrior.level_up()

assert warrior.level == 6
assert warrior.damage == 9
assert warrior.hit_points == 22
assert warrior.attack_range == 2

# Damage below level
warrior.take_damage(5)
assert warrior.hit_points == 22

# Damage equal to level
warrior.take_damage(6)
assert warrior.hit_points == 22

# Damage above level
warrior.take_damage(10)
assert warrior.hit_points == 18

print("Warrior tests PASSED!")


# Archer tests
archer = Archer("Robin Hood", (5, 8), 20, 1, 7, 10)

archer.level_up()

assert archer.level == 2
assert archer.damage == 9
assert archer.hit_points == 21
assert archer.attack_range == 10

archer.take_damage(5)
assert archer.hit_points == 16

print("Archer tests PASSED!")


# Combat tests
warrior = Warrior("William Wallace", (0, 0), 20, 5, 8, 2)
archer = Archer("Robin Hood", (5, 0), 20, 1, 7, 10)

# Warrior is out of range
warrior.hit(archer)
assert archer.hit_points == 20

# Archer is in range
archer.hit(warrior)
assert warrior.hit_points == 18

# Warrior moves closer
warrior.move((3, 0))
assert warrior.coords == (3, 0)

# Attack exactly at maximum range
warrior.hit(archer)
assert archer.hit_points == 12

# Polymorphism
rock = Rock("Rocky", (4, 0), 5)
table = Furniture("Table", (4, 0), 15)

warrior.hit(rock)
warrior.hit(table)

assert rock.hit_points == 5
assert table.hit_points == 7

print("Combat tests PASSED!")

print(Warrior.__mro__)