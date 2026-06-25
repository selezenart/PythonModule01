#!/usr/bin/python3

class Plant:
    class _Statistics:
        def __init__(self) -> None:
            self.__grow_calls: int = 0
            self.__age_calls: int = 0
            self.__show_calls: int = 0

        def record_grow(self) -> None:
            self.__grow_calls += 1

        def record_age(self) -> None:
            self.__age_calls += 1

        def record_show(self) -> None:
            self.__show_calls += 1

        def get_grow_calls(self) -> int:
            return self.__grow_calls

        def get_age_calls(self) -> int:
            return self.__age_calls

        def get_show_calls(self) -> int:
            return self.__show_calls

        def display(self) -> None:
            print(f"  grow() calls: {self.__grow_calls}")
            print(f"  age() calls: {self.__age_calls}")
            print(f"  show() calls: {self.__show_calls}")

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

    def grow(self, delta: float) -> None:
        if (delta < 0):
            raise ValueError("Growth change cannot be negative")
        else:
            self._stats.record_grow()
            self.set_height(round(self._height + delta, 2))

    def age_up(self, delta: int) -> None:
        if (delta < 0):
            raise ValueError("Age change cannot be negative")
        else:
            self._stats.record_age()
            self.set_age(delta)

    def __str__(self) -> str:
        return (f"{self._name}:"
                f" {round(self._height, 2)}cm, {self._age} days old")

    def show(self) -> None:
        self._stats.record_show()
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
    class _Statistics(Plant._Statistics):
        def __init__(self) -> None:
            super().__init__()
            self.__shade_calls: int = 0

        def record_shade(self) -> None:
            self.__shade_calls += 1

        def get_shade_calls(self) -> int:
            return self.__shade_calls

        def display(self) -> None:
            super().display()
            print(f"  produce_shade() calls: {self.__shade_calls}")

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

    def produce_shade(self) -> str:
        if isinstance(self._stats, Tree._Statistics):
            self._stats.record_shade()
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
