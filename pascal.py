class laptop: 
    def __init__(self, brand, price):
        self.brand = brand
        self.price = price
my_laptop = laptop("Dell", 800)
print("The brand of my laptop is:", my_laptop.brand)
print("The price of my laptop is:", my_laptop.price)

        #Polymorphism
class laptop: 
    def __init__(self, brand, price):
        self.brand = brand
        self.price = price

    def show_details(self):
        print("Brand:", self.brand)
        print("Price:", self.price)
class gaming_laptop(laptop):
    def specs(self):
        print("This is a gaming laptop with high-end specs.")
class work_laptop(laptop):
    def specs(self):
        print("This is a work laptop with productivity features.")
laptop1 = gaming_laptop("HP", 1500)
laptop2 = work_laptop("Lenovo", 1000)
laptop1.specs()
laptop2.specs()

    #Encapsulation
class laptop:
    def __init__(self, brand, price):
        self.__brand = brand  # Private attribute
        self.__price = price  # Private attribute

    def get_brand(self):
        return self.__brand

    def get_price(self):
        return self.__price

    def set_price(self, new_price):
        if new_price > 0:
            self.__price = new_price
        else:
            print("Price must be positive.")

                #Activity 2
class vehicle:
    def move(self):
        print("The vehicle is moving.")
class car(vehicle):
    def move(self):
        print("The car is driving on the road.")
class boat(vehicle):
    def move(self):
        print("The boat is sailing on the water.")
class airplane(vehicle):
    def move(self):
        print("The airplane is flying in the sky.")
v1 = car()
v2 = boat() 
v3 = airplane()
v1.move()       
v2.move()
v3.move()       

    #Activity 3