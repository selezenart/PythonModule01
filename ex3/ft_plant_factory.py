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
        return f"{self.name}: {round(self.height, 2)}cm, {self.age} days old"
    
if __name__ == "__main__":
    plant1 = Plant("Rose", 25, 30)
    plant2 = Plant("Oak", 200, 365)
    plant3 = Plant("Cactus", 5, 90)
    plant4 = Plant("Sunflower", 80, 45)
    plant5 = Plant("Fern", 15, 120)
    plant_array = [plant1, plant2, plant3, plant4, plant5]
    print("=== Garden Factory Output ===")
    for plant in plant_array:
        print(f"Created: {plant}")

    print("=== End of Program ===")