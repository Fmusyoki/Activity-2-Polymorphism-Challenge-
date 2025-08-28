# Base Class for all moving objects
class Movable:
    def move(self):
        raise NotImplementedError("Subclasses must implement this method!")


# Animal classes
class Dog(Movable):
    def move(self):
        print("Running 🐕")


class Fish(Movable):
    def move(self):
        print("Swimming 🐟")


class Bird(Movable):
    def move(self):
        print("Flying 🐦")


# Vehicle classes
class Car(Movable):
    def move(self):
        print("Driving 🚗")


class Plane(Movable):
    def move(self):
        print("Flying ✈️")


class Bicycle(Movable):
    def move(self):
        print("Pedaling 🚲")


# Example usage
def main():
    # Creating instances of each class
    dog = Dog()
    fish = Fish()
    bird = Bird()
    car = Car()
    plane = Plane()
    bicycle = Bicycle()

    # List of all movable objects
    movables = [dog, fish, bird, car, plane, bicycle]

    # Call move() for each object
    for movable in movables:
        movable.move()


if __name__ == "__main__":
    main()
