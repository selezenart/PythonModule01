#!/usr/bin/python3

class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name: str = name
        self.height: float = height
        self.age: int = age

    def set_age(self, age: int) -> None:
        self.age = age

    def set_name(self, name: str) -> None:
        self.name = name

    def set_height(self, height: float) -> None:
        self.height = height

    def grow(self, delta: float) -> None:
        self.set_height(round(self.height + delta, 2))

    def age_up(self, delta: int) -> None:
        self.set_age(self.age + delta)

    def __str__(self) -> str:
        return f"{self.name}: {round(self.height, 2)}cm, {self.age} days old"

    def show(self) -> None:
        print(self)


if __name__ == "__main__":
    plant1: Plant = Plant("Rose", 25, 30)
    plant2: Plant = Plant("Oak", 200, 365)
    plant3: Plant = Plant("Cactus", 5, 90)
    plant4: Plant = Plant("Sunflower", 80, 45)
    plant5: Plant = Plant("Fern", 15, 120)
    plant_array: list[Plant] = [plant1, plant2, plant3, plant4, plant5]
    print("=== Garden Factory Output ===")
    for plant in plant_array:
        print(f"Created: {plant}")

    print("=== End of Program ===")
