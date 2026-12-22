
class Vehicle:
    def __init__(self, brand):
        self.brand = brand

    def start(self):
        print(self.brand + " is starting.")

    def move(self):
        print(self.brand + " is moving.")


class Car(Vehicle):
    def start(self):
        print(self.brand + " car engine started.")

    def move(self):
        print(self.brand + " car is driving.")


class Bicycle(Vehicle):
    def start(self):
        print(self.brand + " bicycle is ready.")

    def move(self):
        print(self.brand + " bicycle is riding.")


car = Car("Toyota")
bicycle = Bicycle("Trek")

car.start()
car.move()

bicycle.start()
bicycle.move()