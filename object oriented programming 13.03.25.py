# Class definition
class Human:
    name=None
    age=None
    gender=None

# Object definition
obj1=Human()
obj1.name='Bob'
obj1.age=18
obj1.gender='M'
print(obj1.name)
print(obj1.age)
print(obj1.gender)

obj2=Human()
obj2.name='Norik'
obj2.age=16
obj2.gender='M'
print(obj2.name)
print(obj2.age)
print(obj2.gender)




# Class definition
class Book:
    name=None
    pages=None
    type=None
    author=None

# Object definition
obj1=Book()
obj1.name='Annoying Orange'
obj1.pages=302
obj1.type='Fantasy'
obj1.author='Rohl Dahl'
print(obj1.name)
print(obj1.pages)
print(obj1.type)
print(obj1.author)

obj2=Book()
obj2.name='Horrible Kings'
obj2.pages=158
obj2.type='History'
obj2.author='Horrible Histories'
print(obj2.name)
print(obj2.pages)
print(obj2.type)
print(obj2.author)




# Class definition
class Shape:
    name=None
    sides=None
    colour=None
    length=None
    width=None
    
    def area(self):
        areas = self.length * self.width
        print(areas)

    def perimeter(self, length, sides):
        perimeters =  length * sides
        print(perimeters)

# Object definition
obj1=Shape()
obj1.name='Square'
obj1.sides='4'
obj1.colour='Red'
obj1.length='2cm'
obj1.width='2cm'
print(obj1.name)
print(obj1.sides)
print(obj1.colour)
print(obj1.length)
print(obj1.width)

obj1=Shape()
obj1.length=int(input("Enter length"))
obj1.width=int(input("Enter width"))
obj1.area()

obj1=Shape()
obj1.sides=int(input("Enter sides"))
obj1.length=int(input("Enter length"))
obj1.perimeter()




# Class definition
class Animal:
    name=None
    breed=None
    isPet=None
    colour=None
    dob=None

# Object definition
obj1=Animal()
obj1.name='Dog'
obj1.breed='Husky'
obj1.isPet='Yes'
obj1.colour='Grey'
obj1.dob='Yes'
print(obj1.name)
print(obj1.breed)
print(obj1.isPet)
print(obj1.colour)
print(obj1.dob)
