#1
class Book:
    def __init__(self, title, author, year_published):
        self.title=title
        self.author=author
        self.year_published=year_published
    def get_summary(self, title, author, year_published):
        print(f"{title} by {author}, published in {year_published}")

obj1=Book("Macbeth", "Shakespeare", 1623)
obj1.get_summary()


#2
class ZooAnimal:
    def __init__(self, name, species, age):
        self.name=name
        self.species=species
        self.age=age
    def make_sound(self):
        print("The animal makes a sound.")

obj1=ZooAnimal("Bob", "Lion", 13)
obj1.make_sound()


#4
class Calculator:
    def __init__(self, a, b):
        self.a=a
        self.b=b
    def add(self, a, b)
        print(a+b)
    def subtract(self, a, b)
        print(a-b)
    def multiply(self, a, b)
         print(a*b)
    def divide(self, a, b)
        print(a/b)

obj1 = Calculator(15,5)
obj1.add()
obj1.subtract()
obj1.multiply()
obj1.divide()
