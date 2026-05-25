'''
Inheritance:
Create an Electric Car class that inherits from the car class and has an additional attribute for battery size.

Encapsulation:
Modify the Car class to make the brand attribute private and provide a getter method to access it.

Polymorphism:
Demonstrate polymorphism by defining a method fuel_type in both Car and ElectricCar classes, but with different behaviors.
'''


class Car:
    def __init__(self, brand, model):
        self.__brand = brand # private attribute, double underscore means private
        self.model = model


    #getter method to access the private attribute brand
    def get_brand(self):
        return self.__brand

    #setter method to modify the private attribute brand
    def set_brand(self, new_brand):
        self.__brand = new_brand

    def fuel_type(self):
        return "Petrol/Diesel"


class ElectricCar(Car):
    def __init__(self, brand, model, battery_size):
        super().__init__(brand, model)
        self.battery_size = battery_size

    def fuel_type(self):
        return "Electric Charge"


my_car = ElectricCar("Tesla", "Model S", "80kWh")



#print(f"My car is a {my_car.brand} {my_car.model} with a {my_car.battery_size} battery size.") # This will raise an error because brand is private
#print(my_car.get_brand()) # This will work properly



my_car.set_brand("Model X") # Setting a new brand using setter method
# print(my_car.get_brand())
print(my_car.fuel_type())

my_car2 = Car("Honda", "Civic")
print(my_car2.fuel_type())

