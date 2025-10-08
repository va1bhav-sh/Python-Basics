# Create a class “Programmer” for storing information of few programmers working at Microsoft. 
 
class Programmer:
    company = "Microsoft"  # Class attribute shared by all Programmer objects

    def __init__(self, name, salary, pin):
        # Constructor method to initialize each object’s attributes
        self.name = name      # Instance attribute: name of the programmer
        self.salary = salary  # Instance attribute: salary of the programmer
        self.pin = pin        # Instance attribute: pin of the programmer

# Create an object (instance) of the Programmer class
p = Programmer("Harry", 120000, 23434)

# Print the details of the object
print(p.name, p.salary, p.pin)

r = Programmer("Rohan", 120000, 23434)
print(r.name, r.salary, r.pin)