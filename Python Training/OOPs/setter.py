class Car:
    def __init__(self, name, model):
        self.name = name
        self.__model = model

    def set_model(self, new_model):
        self.__model = new_model

    def get_mode(self):
        return self.__model


my_car = Car("Toyota", "Corolla")

my_car.set_model("Camry") 
print(my_car.get_mode())