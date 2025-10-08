class Employee:
    a=1
    @classmethod
    def show(self):#Here, self actually refers to the class, not the instance. So self.a is equivalent to Employee.a
        print(f"The class attribute of a is {self.a}")

e=Employee()
e.a=45
e.show()#The output will be 45 bcs we created instance attribute but if we use @classmethod the output will be 1