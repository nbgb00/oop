class Human:
    def __init__(self,name,password,salary):
        self.name=name
        self.__password=password
        self._salary=salary
    def setPassword(self, newPass):
        self.__password=newPass
    def getSalary(self):
        print(self._salary)

obj1=Human("Bob","Password123",30000)
obj1.setPassword()
obj1.getSalary()
