class Employee:
    company="ITC"
    name="Vaibhav"
    salary=3423424
    def show(self):
        print(f"The name is {self.name} and the salary is {self.salary}")

class Coder:
    language="Python"
    def printLanguage(self):
        print(f"Out of all the languages here is your language:{self.language}")

#Multiple Inheritance:

class Programmer(Employee,Coder):#In this i jcan use all the functions and methods defined in upper two classes
    company="ITC Infotech"
    def showLanguage(self):
        print(f"The name is {self.name} and he is good with {self.language} language")




a=Employee()
b=Programmer()
b.show()
b.printLanguage()
b.showLanguage()
print(a.company,b.company)