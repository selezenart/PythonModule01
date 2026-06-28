#!/usr/bin/python3

class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name: str = name
        self.height: float = height
        self.age: int = age

    def __str__(self) -> str:
        return (
            f"Plant: {self.name}\n"
            f"Height: {self.height}cm\n"
            f"Age: {self.age} days"
        )

    def show(self) -> None:
        print(self)


if __name__ == "__main__":
    plant: Plant = Plant("Rose", 25, 30)
    print("=== Welcome to My Garden ===")
    print(plant, '\n')
    print("=== End of Program ===")
