class Animal:
    def speak(self):
        print("The animal makes a sound.")

#Child class
class Dog(Animal):
    def speak(self):
        print("The dog barks.")

#Child class
class Cat(Animal):
    def speak(self):
        print("The cat meows.")

a = Animal()
b = Dog()
c = Cat()

#Call speak method on each
a.speak() #Output: The animal makes a sound.
b.speak() #Output: The dog barks.
c.speak() #Output: The cat meows.
