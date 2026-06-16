class Vehicle:
    def __init__(self, brand, speed = 0, fuel = "Petrol"):
        self.brand = brand
        self.speed = speed
        self.fuel = fuel
    
    def accelerate(self, amt = 10):
        self.speed += amt
        print(f"{self.brand} accelerated to {self.speed} km/h.")

    def brake(self, amt = 10):
        self.speed = max(0, self.speed - amt)
        print(f"{self.brand} slowed down to {self.speed} km/h.")

    def __str__(self):
        return f"{self.brand} - Speed: {self.speed} km/h, Fuel: {self.fuel}"
    
class Car(Vehicle):
    def __init__(self, brand, fuel = "Petrol", doors = 4):
        super().__init__(brand, fuel = fuel)
        self.doors = doors

class Motorcycle(Vehicle):
    def __init__(self, brand, fuel = "Petrol", has_sidecar = False):
        super().__init__(brand, fuel = fuel)
        self.has_sidecar = has_sidecar

class ElectricCar(Car):
    def __init__(self, brand, speed = 0, battery_capacity = 100):
        super().__init__(brand, fuel = "Electric", doors = 4)
        self.speed = speed
        self.battery_capacity = battery_capacity

    def charge(self):
        print(f"{self.brand} is charging. Battery capacity: {self.battery_capacity} kWh.")
    
    def accelerate(self, amt = 10):
        self.speed += amt
        print(f"{self.brand} accelerates silently. Speed: {self.speed} km/h.")
    
    def brake(self, amt = 10):
        self.speed = max(0, self.speed - amt)
        print(f"{self.brand} slows down silently. Speed: {self.speed} km/h.")

    def __str__(self):
        return super().__str__() + f" - Battery Capacity: {self.battery_capacity} kWh"

# Example usage
if __name__ == "__main__":
    car = Car("Toyota")
    motorcycle = Motorcycle("Harley-Davidson", has_sidecar=True)
    electric_car = ElectricCar("Tesla", battery_capacity=75)

    print(car)
    print(motorcycle)
    print(electric_car)

    car.accelerate()
    motorcycle.accelerate(20)
    electric_car.accelerate(30)

    car.brake()
    motorcycle.brake(15)
    electric_car.brake(25)

    electric_car.charge()

