#!/usr/bin/python3

class Plant:
    def __init__(self, name, height, age):
        self.name = name
        self.height = height
        self.age = age
    
    def set_age(self, age):
        self.age = age

    def set_name(self, name):
        self.name = name
    
    def set_height(self, height):
        self.height = height

    def grow(self, delta):
        self.set_height(round(self.height + delta, 2))

    def age_up(self, delta):
        self.set_age(self.age + delta)

    def __str__(self):
        return f"{self.name}: {self.height}cm, {self.age} days old"
    
if __name__ == "__main__":
    plant1 = Plant("Rose", 24.2, 29)
    print("=== Garden Plant Registry ===")
    for i in range(7):
        print(f"=== Day {i+1} ===")
        plant1.grow(0.8)
        plant1.age_up(1)
        print(plant1)
    print("=== End of Program ===")