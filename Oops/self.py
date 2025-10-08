class Employee:
    language="Python"#Class attribute
    salary=120000

    def getInfo(self):
        print(f"The language is {self.language}.The salary is {self.salary}")
    
    @staticmethod #static method does'nt need any object
    def greet():
        print("Good Morning")

harry=Employee()
harry.language="Java Script"#Instance attribute
harry.getInfo()
harry.greet()
Employee.getInfo(harry)

