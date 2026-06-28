#!/usr/bin/python3

class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        if age < 0:
            raise ValueError("Age must be positive value.")
        if height < 0:
            raise ValueError("Height must be positive value.")
        self._name: str = name
        self._height: float = height
        self._age: int = age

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
            self.set_height(round(self._height + delta, 2))

    def age_up(self, delta: int) -> None:
        if (delta < 0):
            raise ValueError("Age change cannot be negative")
        else:
            self.set_age(delta)

    def __str__(self) -> str:
        return (f"{self._name}:"
                f" {round(self._height, 2)}cm, {self._age} days old")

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

    def set_nutritional_value(self, nutritional_value: float) -> None:
        if (nutritional_value < 0):
            print("Nutritional value update rejected")
        else:
            self._nutritional_value = nutritional_value
            print(f"Nutritional value updated: {nutritional_value}")

    def get_harvest_season(self) -> str:
        return self._harvset_season

    def get_nutritional_value(self) -> float:
        return self._nutritional_value

    def show(self) -> None:
        super().show()
        print(f"Harvest season in {self._harvset_season}\n"
              f"Nutritional value: {self._nutritional_value}")


if __name__ == "__main__":
    print("=== Garden Security System ===\n")

    print("--- Flower ---")
    flower: Flower = Flower("Rose", 25, 30, "red")
    flower.show()
    print("Valid sets:")
    flower.set_name("Tulip")
    flower.set_height(30)
    flower.set_age(12)
    flower.set_color("yellow")
    flower.show()
    print("Invalid sets:")
    flower.set_height(-5)
    flower.set_age(-2)
    flower.show()
    print()

    print("--- Tree ---")
    tree: Tree = Tree("Oak", 365, 200, 15)
    tree.show()
    print(tree.produce_shade())
    print("Valid sets:")
    tree.set_height(250)
    tree.set_trunk_diameter(20)
    print(f"Trunk diameter: {tree.get_trunk_diameter()}")
    print("Invalid sets:")
    tree.set_trunk_diameter(-3)
    tree.set_height(-10)
    tree.show()
    print()

    print("--- Vegeatble ---")
    veg: Vegeatble = Vegeatble("Carrot", 10, 20, "autumn")
    veg.show()
    print(f"Start nutritional value: {veg.get_nutritional_value()}")
    print("Grow + age up (raise nutritional value):")
    veg.grow(5)
    veg.age_up(3)
    print(f"Nutritional value: {veg.get_nutritional_value()}")
    veg.show()
    print("Valid sets:")
    veg.set_harvest_season("spring")
    print("Invalid sets:")
    veg.set_nutritional_value(-1)
    veg.show()
    print()

    print("=== Catch construction errors ===")
    try:
        bad_plant: Plant = Plant("Bamboo", -100, -365)
    except ValueError as e:
        print(f"Plant error: {e}")
    finally:
        print("Plant block done, program continues")

    try:
        bad_tree: Tree = Tree("Pine", 100, 50, -8)
    except ValueError as e:
        print(f"Tree error: {e}")
    finally:
        print("Tree block done, program continues")

    try:
        bad_veg: Vegeatble = Vegeatble("Potato", 10, -20, "winter")
    except ValueError as e:
        print(f"Vegeatble error: {e}")
    finally:
        print("Vegeatble block done, program continues")

    print("=== End of Program ===")
