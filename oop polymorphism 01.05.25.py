#1
class Shape:
    def area(self):
        print(self)

class Circle(Shape):
    def area(self, pi, radius):
        print((pi * radius) * (pi * radius))

class Rectangle(Shape):
    def area(self, length, width):
        print(length * width)

class Triangle(Shape):
    def area(self, length, width):
        print((length * width) / 2)

circle=Circle(3.14, 6)
rectangle=Rectangle(3, 6)
triangle=Triangle(3, 6)

for i in(circle, rectangle, triangle):
    i.area()



#2
class Animal:
    def make_sound(self):
        print(self)

class Dog(Animal):
    def make_sound(self):
        print("Woof")

class Cat(Animal):
    def make_sound(self):
        print("Meow")

class Cow(Animal):
    def make_sound(self):
        print("Moo")

dog=Dog()
cat=Cat()
cow=Cow()

for i in(dog, cat, cow):
    i.make_sound()



#3
class Vehicle:
    def move(self):
        print(self)

class Car(Vehicle):
    def move(self):
        print("Car is moving")

class Bike(Vehicle):
    def move(self):
        print("Bike is moving")

class Boat(Vehicle):
    def move(self):
        print("Boat is moving")

car=Car()
bike=Bike()
boat=Boat()

for i in(car, bike, boat):
    i.move()



#4
class Person:
    def greet(self):
        print(self)

class Student(Person):
    def greet(self):
        print("Hello, student")

class Teacher(Person):
    def greet(self):
        print("Hello, teacher")

class Doctor(Person):
    def greet(self):
        print("Hello, doctor")

student=Student()
teacher=Teacher()
doctor=Doctor()

for i in(student, teacher, doctor):
    i.greet()



#5
class Employee:
    def calculate_salary(self):
        print(self)

class Manager(Employee):
    def calculate_salary(self):
        print(15000 * 4)

class Developer(Employee):
    def calculate_salary(self):
        print(15000*3)

class Intern(Employee):
    def calculate_salary(self):
        print(15000*1)

manager=Manager()
developer=Developer()
intern=Intern()

for i in(manager, developer, intern):
    i.calculate_salary()



6
class Notification:
    def send(self):
        print(self)

class EmailNotification(Notification):
    def send(self):
        print("Email notification sent")

class SMSNotification(Notification):
    def send(self):
        print("SMS notification sent")

class PushNotification(Notification):
    def send(self):
        print("Push notification sent")

emailnotification=EmailNotification()
smsnotification=SMSNotification()
pushnotification=PushNotification()

for i in(emailnotification, smsnotification, pushnotification):
    i.send()
