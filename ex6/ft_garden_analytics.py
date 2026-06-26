#!/usr/bin/python3

import functools
from collections import defaultdict
from typing import Any, Callable


def tracked(func: Callable[..., Any]) -> Callable[..., Any]:
    @functools.wraps(func)
    def wrapper(self: "Plant", *args: Any, **kwargs: Any) -> Any:
        self._stats.record(func.__name__)
        return func(self, *args, **kwargs)
    return wrapper


class Plant:
    class _Statistics:
        def __init__(self) -> None:
            self._calls: dict[str, int] = defaultdict(int)
            for name in ("grow", "age_up", "show"):
                self._calls[name] = 0

        def record(self, name: str) -> None:
            self._calls[name] += 1

        def get(self, name: str) -> int:
            return self._calls[name]

        def display(self) -> None:
            for name, count in self._calls.items():
                print(f"  {name}() calls: {count}")

    def __init__(self, name: str, height: float, age: int) -> None:
        if age < 0:
            raise ValueError("Age must be positive value.")
        if height < 0:
            raise ValueError("Height must be positive value.")
        self._name: str = name
        self._height: float = height
        self._age: int = age
        self._stats: Plant._Statistics = self._Statistics()

    @staticmethod
    def is_older_than_year(age: int) -> bool:
        return age > 365

    @classmethod
    def create_anonymous(cls) -> "Plant":
        return cls("Unknown", 0, 0)

    def get_stats(self) -> "Plant._Statistics":
        return self._stats

    def set_age(self, age: int) -> None:
        if (age < 0):
            print("Age update rejected")
        else:
            self._age = age
            print(f"Age updated: {age} days")

    def set_name(self, name: str) -> None:
        print(f"Name was updated: {name}")
        self._name = name

    def set_height(self, height: float) -> None:
        if (height < 0):
            print("Height update rejected")
        else:
            self._height = height
            print(f"Height updated: {height}")

    def get_name(self) -> str:
        return self._name

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._age

    @tracked
    def grow(self, delta: float) -> None:
        if (delta < 0):
            raise ValueError("Growth change cannot be negative")
        else:
            self.set_height(round(self._height + delta, 2))

    @tracked
    def age_up(self, delta: int) -> None:
        if (delta < 0):
            raise ValueError("Age change cannot be negative")
        else:
            self.set_age(delta)

    def __str__(self) -> str:
        return (f"{self._name}:"
                f" {round(self._height, 2)}cm, {self._age} days old")

    @tracked
    def show(self) -> None:
        print(self)


class Flower(Plant):
    def __init__(self, name: str, height: float, age: int, color: str) -> None:
        super().__init__(name, height, age)
        self._color: str = color

    def set_color(self, color: str) -> None:
        print(f"Color was updated: {color}")
        self._color = color

    def get_color(self) -> str:
        return self._color

    def bloom(self) -> None:
        if (self._age > 10):
            print(f"Flower {self._name} bloomed with {self._color} color")
        else:
            print(f"Flower {self._name} needs {10 - self._age} days to bloom")

    def show(self) -> None:
        super().show()
        self.bloom()


class Seed(Flower):
    def __init__(self, name: str, height: float, age: int, color: str,
                 num_seeds: int = 0) -> None:
        super().__init__(name, height, age, color)
        self._num_seeds: int = num_seeds

    def get_num_seeds(self) -> int:
        return self._num_seeds

    def show(self) -> None:
        super().show()
        if self._age > 10:
            print(f"Bloomed and holds {self._num_seeds} seeds")
        else:
            print("Not bloomed yet, no seeds")


class Tree(Plant):
    def __init__(self, name: str, age: int, height: float,
                 trunk_diameter: float) -> None:
        super().__init__(age=age, height=height, name=name)
        if trunk_diameter < 0:
            raise ValueError("Trunk diameter must be positive value.")
        else:
            self._trunk_dianeter: float = trunk_diameter

    def set_trunk_diameter(self, trunk_diameter: float) -> None:
        if (trunk_diameter < 0):
            print("Trunk diameter update rejected")
        else:
            self._trunk_dianeter = trunk_diameter
            print(f"Trunk diameter updated: {trunk_diameter}")

    def get_trunk_diameter(self) -> float:
        return self._trunk_dianeter

    @tracked
    def produce_shade(self) -> str:
        return (f"Tree {self._name} produces "
                f"{self._height*self._trunk_dianeter} cm^2 of shade")

    def show(self) -> None:
        super().show()
        print(f"Trunk is {self._trunk_dianeter}cm in diameter")


class Vegeatble(Plant):
    def __init__(self, name: str, height: float, age: int,
                 harvest_season: str):
        super().__init__(name, height, age)
        self._harvset_season: str = harvest_season
        self._nutritional_value: float = 0

    def grow(self, delta: float) -> None:
        super().grow(delta)
        self._nutritional_value = round(self._nutritional_value + delta, 2)
        print(f"Nutritional value increased to {self._nutritional_value}")

    def age_up(self, delta: int) -> None:
        super().age_up(delta)
        self._nutritional_value = round(self._nutritional_value + delta, 2)
        print(f"Nutritional value increased to {self._nutritional_value}")

    def set_harvest_season(self, harvest_season: str) -> None:
        print(f"Harvest season was updated: {harvest_season}")
        self._harvset_season = harvest_season

    def get_harvest_season(self) -> str:
        return self._harvset_season

    def get_nutritional_value(self) -> float:
        return self._nutritional_value

    def show(self) -> None:
        super().show()
        print(f"Harvest season in {self._harvset_season}\n"
              f"Nutritional value: {self._nutritional_value}")


def display_statistics(plant: Plant) -> None:
    print(f"Statistics for {plant.get_name()}:")
    plant.get_stats().display()


if __name__ == "__main__":
    print("=== Garden Analytics ===\n")

    print("--- Static method: is_older_than_year ---")
    print(f"400 days older than year? {Plant.is_older_than_year(400)}")
    print(f"100 days older than year? {Plant.is_older_than_year(100)}\n")

    print("--- Class method: create_anonymous ---")
    anon: Plant = Plant.create_anonymous()
    anon.show()
    print()

    print("--- Flower ---")
    flower: Flower = Flower("Rose", 25, 30, "red")
    flower.grow(5)
    flower.age_up(31)
    flower.show()
    display_statistics(flower)
    print()

    print("--- Seed ---")
    seed: Seed = Seed("Sunflower", 10, 20, "yellow", 50)
    seed.grow(3)
    seed.show()
    display_statistics(seed)
    print()

    print("--- Tree ---")
    tree: Tree = Tree("Oak", 365, 200, 15)
    tree.grow(10)
    print(tree.produce_shade())
    print(tree.produce_shade())
    tree.show()
    display_statistics(tree)
    print()

    print("--- Vegeatble ---")
    veg: Vegeatble = Vegeatble("Carrot", 10, 20, "autumn")
    veg.grow(5)
    veg.age_up(3)
    veg.show()
    display_statistics(veg)
    print()

    print("=== End of Program ===")
