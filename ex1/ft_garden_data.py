#!/usr/bin/python3

class Plant:
    def __init__(self, name, height, age):
        self.name = name
        self.height = height
        self.age = age

    def __str__(self):
        return f"{self.name}: {self.height}cm, {self.age} days old"
    
if __name__ == "__main__":
    plant1 = Plant("Rose", "25", "30")
    plant2 = Plant("Sunflower", "80", "45")
    plant3 = Plant("Cactus", "15", "120")
    plant_array = [plant1, plant2, plant3]
    print("=== Garden Plant Registry ===")
    for plant in plant_array:
        print(plant)
    print("=== End of Program ===")