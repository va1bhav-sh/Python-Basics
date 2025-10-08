# 3. Create a class ‘Employee’ and add salary and increment properties to it. 
# Write a method ‘salaryAfterIncrement’ method with a @property decorator with a setter 
# which changes the value of increment based on the salary. 
class Employee:
    salary = 555  # Base salary
    increment = 20  # Increment percentage

    @property
    def salaryAfterIncrement(self):
        # Calculate and return salary after adding the increment percentage
        return (self.salary + self.salary * (self.increment / 100))
    
    @salaryAfterIncrement.setter
    def salaryAfterIncrement(self, salary):
        # Calculate and update the increment percentage
        # so that salaryAfterIncrement becomes equal to the new salary set by the user
        self.increment = ((salary / self.salary) - 1) * 100

# Create an Employee object
e = Employee()

# Print the current salary after applying the increment (234 + 20% of 234 = 280.8)
print(e.salaryAfterIncrement)#getter

# Set a new desired salaryAfterIncrement to 280.8
# This will automatically adjust the increment percentage to match that salary
#Instead of just storing the value 280.8, it runs the setter logic → recalculating what increment is needed to reach that salary.
e.salaryAfterIncrement = 666.0 #setter

# Print the updated increment percentage (should be 20.0)
print(e.increment)
