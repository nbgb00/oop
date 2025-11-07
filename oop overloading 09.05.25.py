# Version 1
class Calculator:
    def add(self, a=0, b=0, c=0):
        return a+b+c

calc = Calculator()
print(calc.add())            # 0
print(calc.add(5))           # 5
print(calc.add(5, 10))       # 15
print(calc.add(5, 10, 15))   # 30


# Version 2
class Calculator:
    def add(self, *args):
        return sum(args)
    
calc = Calculator()
print(calc.add(1,2))
print(calc.add(1,2,3,4))
print(calc.add())
