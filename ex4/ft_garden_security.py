#!/usr/bin/python3

class Plant:
    def __init__(self, name: str, height: float = 0.1, age: int = 1) -> None:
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
        self._name: str = name

    def set_height(self, height: float) -> None:
        if (height < 0):
            print("Height update rejected")
        else:
            self.height = height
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
            self.set_height(round(self.height + delta, 2))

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


if __name__ == "__main__":
    print("=== Garden Security System ===")
    plant1: Plant = Plant("Rose", 25, 30)
    print(f"Plant created: {plant1}")
    plant2: Plant = Plant("Oak")
    print(f"Plant created: {plant2}", '\n')
    plant1.set_name("Mint")
    plant1.set_age(31)
    plant1.set_height(26)
    print(f"Current satate: {plant1}")
    plant2.set_age(-1)
    plant2.set_height(-2)
    print(f"Current satate: {plant2}")
    print("=== Catch error ===")
    try:
        plant3: Plant = Plant("Bamboo", -100, -365)
    except ValueError as e:
        print(str(e))
    finally:
        print("=== End of Program ===")
