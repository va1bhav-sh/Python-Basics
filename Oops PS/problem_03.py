#Create a class with a class attribute a; create an object from it and set ‘a’ 
# directly using ‘object.a = 0’. Does this change the class attribute? 
class MyClass:
    a = 10  # class attribute

# Create an object
obj = MyClass()

# Change a using the object
obj.a = 0

# Print values
print("obj.a =", obj.a)        # 0 (instance attribute)
print("MyClass.a =", MyClass.a)  # 10 (class attribute)
#No, changing a via object.a = 0 does not change the class attribute. It only creates or modifies an instance attribute named a.