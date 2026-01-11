class Car:
    def __init__(self, make, model, year, color):
        self.make = make
        self.model = model
        self.year = year
        self.color = color

    def start_engine(self):
        return f"The {self.color} {self.make} {self.model} engine started."

    def stop_engine(self):
        return f"The {self.color} {self.make} {self.model} engine stopped."

    def honk(self):
        return f"The {self.color} {self.make} {self.model} goes beep beep!"

# Creating multiple Car objects
car1 = Car("Toyota", "Camry", 2020, "red")
car2 = Car("Honda", "Civic", 2018, "blue")
car3 = Car("Ford", "Mustang", 2021, "black")

# Calling methods on the car objects
print(car1.start_engine())
print(car1.honk())
print(car1.stop_engine())


