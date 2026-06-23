#!/usr/bin/python3

class Plant:
    def __init__(self, name, height, age):
        self.name = name
        self.height = height
        self.age = age

    def __str__(self):
        return f"Plant: {self.name}\nHeight: {self.height}cm\nAge: {self.age} days"
    
if __name__ == "__main__":
    plant = Plant("Rose", "25", "30")
    print("=== Welcome to My Garden ===")
    print(plant, '\n')
    print("=== End of Program ===")