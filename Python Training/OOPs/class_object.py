#create a Car class with attributes like brand and model. Then create an instance of this class

class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model


my_car = Car("Toyota", "Corolla")
print(f"My car is a {my_car.brand} {my_car.model}. ")

my_car2 = Car("Honda", "Civic")
print(f"My car is a {my_car2.brand} {my_car2.model}. ")