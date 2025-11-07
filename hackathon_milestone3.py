#11
class Animal:
    def __init__(self, name):
        self.name=name

class Dog(Animal):
    def __int__(self, name, breed):
        super().__init__(name)
        self.breed=breed

class Cat(Animal):
    def __int__(self, name, breed):
        super().__init__(name)
        self.breed=breed

obj1=Dog("Bob", "Golden Retriever")
print(obj1.name, obj1.breed)

obj2=Cat("Joe", "Siamese")
print(obj2.name, obj2.breed)


#12
class Vehicle:
    def __init__(self, make, year):
        self.make=make
        self.year=year

    def get_info(self, make, year):
        print(make, year)
    
    def start_engine(self):
        print("Engine started")

obj1=Vehicle("Prius", 1997)
obj1.get_info()
obj1.start_engine()
