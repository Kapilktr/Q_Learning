'''
Class Variable:
Add a class variable to Car that keeps track of the number of cars created

Static Method:
Add a static method to the Car class that returns a generic car description.

Property Decorator:
Use a property decorator in the Car class to make the model attribute read-only.
'''

class Car:
    car_count = 0  # Class variable to keep track of the number of cars created
    def __init__(self, brand, model):
        self.__brand = brand
        self.__model = model


        Car.car_count += 1
    
    def get_brand(self):
        return self.__brand

    def set_brand(self, new_brand):
        self.__brand = new_brand

    @staticmethod  # Static method to return a generic car description
    def car_description():
        return "My car description..."
    
    @property  # Property decorator to make the model attribute read-only
    def model(self):
        return self.__model

my_car = Car("Toyota", "Corolla")
my_car2 = Car("Honda", "Civic")
my_car3 = Car("Ford", "Mustang")
my_car3.__model = "Focus"
#print(my_car.car_count) # bad practice to access class variable using instance name
#print(Car.car_count) # best practice to access class variable using class name
#print(my_car3.car_description())
# print(Car.car_description()) # This will work properly

print(my_car3.__model) # This is how to access the private attribute __model