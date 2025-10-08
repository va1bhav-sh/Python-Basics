class Employee:
    language="Python"#Class attribute
    salary=120000

harry=Employee()
harry.name="Harry"#Instance attribute
print(harry.name,harry.language,harry.salary)

vaibhav=Employee()
vaibhav.name="Vaibhav"
print(vaibhav.name,vaibhav.language,vaibhav.salary)
#HEre name is instance attribute and salary and language are class attributes as they directly belong to class