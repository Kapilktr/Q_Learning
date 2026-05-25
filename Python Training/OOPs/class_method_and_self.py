# Add a method to the Car class that displays the full name of the car(brand and model together).


class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model


    def display_full_name(self):
        return f"{self.brand} {self.model}"
    

my_car = Car("Toyota", "Corolla")
print(f"My car is a {my_car.display_full_name()}. ")