#!/usr/bin/python3

class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name: str = name
        self.height: float = height
        self.age: int = age

    def __str__(self) -> str:
        return f"{self.name}: {self.height}cm, {self.age} days old"

    def show(self) -> None:
        print(self)


if __name__ == "__main__":
    plant1: Plant = Plant("Rose", 25, 30)
    plant2: Plant = Plant("Sunflower", 80, 45)
    plant3: Plant = Plant("Cactus", 15, 120)
    plant_array: list[Plant] = [plant1, plant2, plant3]
    print("=== Garden Plant Registry ===")
    for plant in plant_array:
        plant.show()
    print("=== End of Program ===")
