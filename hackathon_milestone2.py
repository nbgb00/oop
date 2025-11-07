#6
class Player:
    def __init__(self, name, level, health):
        self.name=name
        self.level=level
        self.health=health
    def get_info(self, name, level, health):
        print(name, level, health)

obj1 = Player("Bob", 50, 250)
obj1.get_info()


#7
class WeatherReport:
    def __init__(self, temperature, humidity):
        self.tempature=temperature
        self.humidity=humidity
    def display(self, temperature, humidity):
        print(temperature, humidity)

obj1=WeatherReport(30, "High")
obj1.display()


#8
class Car:
    def __init__(self, make, model)
        self.make=make
        self.model=model
    def display(self, make, model)
        print(f"New car created: {make} - {model}")

obj1=Car("Toyota", "Prius")
obj1.display()
