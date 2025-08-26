# 🐍 OOP Concepts in Python
# This file demonstrates Classes, Polymorphism, Encapsulation, and Inheritance.

# -----------------------------------------------------------
# 1️⃣ Classes and Objects
# -----------------------------------------------------------

class Laptop: 
    def __init__(self, brand, price):
        self.brand = brand
        self.price = price

# Create an object
my_laptop = Laptop("Dell", 800)
print("The brand of my laptop is:", my_laptop.brand)
print("The price of my laptop is:", my_laptop.price)

print("\n--- Polymorphism Example ---")

# -----------------------------------------------------------
# 2️⃣ Polymorphism
# -----------------------------------------------------------

class Laptop: 
    def __init__(self, brand, price):
        self.brand = brand
        self.price = price

    def show_details(self):
        print("Brand:", self.brand)
        print("Price:", self.price)

class GamingLaptop(Laptop):
    def specs(self):
        print("This is a gaming laptop with high-end specs.")

class WorkLaptop(Laptop):
    def specs(self):
        print("This is a work laptop with productivity features.")

# Objects
laptop1 = GamingLaptop("HP", 1500)
laptop2 = WorkLaptop("Lenovo", 1000)

laptop1.specs()
laptop2.specs()

print("\n--- Encapsulation Example ---")

# -----------------------------------------------------------
# 3️⃣ Encapsulation
# -----------------------------------------------------------

class Laptop:
    def __init__(self, brand, price):
        self.__brand = brand  # Private attribute
        self.__price = price  # Private attribute

    # Getter methods
    def get_brand(self):
        return self.__brand

    def get_price(self):
        return self.__price

    # Setter method
    def set_price(self, new_price):
        if new_price > 0:
            self.__price = new_price
        else:
            print("Price must be positive.")

# Object
lap = Laptop("Asus", 1200)
print("Brand:", lap.get_brand())
print("Original Price:", lap.get_price())

lap.set_price(1400)  # Update price
print("Updated Price:", lap.get_price())

lap.set_price(-500)  # Invalid price

print("\n--- Inheritance Example ---")

# -----------------------------------------------------------
# 4️⃣ Inheritance
# -----------------------------------------------------------

class Vehicle:
    def move(self):
        print("The vehicle is moving.")

class Car(Vehicle):
    def move(self):
        print("The car is driving on the road.")

class Boat(Vehicle):
    def move(self):
        print("The boat is sailing on the water.")

class Airplane(Vehicle):
    def move(self):
        print("The airplane is flying in the sky.")

# Objects
v1 = Car()
v2 = Boat() 
v3 = Airplane()

v1.move()       
v2.move()
v3.move()

# -----------------------------------------------------------
# ✅ End of File
# -----------------------------------------------------------
