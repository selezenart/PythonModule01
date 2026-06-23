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
        return f"{self.name}: {self.height}cm, {self.age} days old"

    def show(self) -> None:
        print(self)


if __name__ == "__main__":
    plant1 = Plant("Rose", 24.2, 29)
    print("=== Garden Plant Growth ===")
    for i in range(7):
        print(f"=== Day {i+1} ===")
        plant1.grow(0.8)
        plant1.age_up(1)
        print(plant1)
    print("=== End of Program ===")
