class Employee:
    language="Python"#Class attribute
    salary=120000
    def __init__(self,name,salary,language):#dunder method which is automatically called
        self.name=name
        self.salary=salary
        self.language=language
        print("I am creating an object")

    def getInfo(self):
        print(f"The language is {self.language}.The salary is {self.salary}")
    
    @staticmethod #static method does'nt need any object
    def greet():
        print("Good Morning")

harry=Employee("Harry",130000,"JavaScript")
harry.name="Harry"
print(harry.name,harry.salary,harry.language)

