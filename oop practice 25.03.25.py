class Employee:

    def __int__(self,Name,Age,ID,Salary):
        self.Name=Name
        self.Age=Age
        self.ID=ID
        self.Salary=Salary
    
    def getInfo(self):
        print(self.Name)
        print(self.Age)
        print(self.ID)
        print(self.Salary)

obj1=Employee('Bob','21','E78','£30000')
obj1.getInfo()
obj1.showSalary()
print(obj1.Name)



class Student:

    def __int__(self,Name,Age,Grades):
        self.Name=Name
        self.Age=Age
        self.Grades=Grades

    def getInfo(self):
        print(self.Name)
        print(self.Age)
        print(self.Grades)
    
    def setGrades(self, grades):
        self.grades=grades
        print(self.grades)

obj1=Student('Bob','16','A+')
obj1.getInfo()
obj1.setGrades()
print(obj1.Name) 
