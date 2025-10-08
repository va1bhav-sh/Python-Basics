#Arithmetic operator
a=5
b=3
c=a+b
print(c)
#Assignment Operators
a=4-2#Assign 4-2 to a
print(a)
b=6
b+=3#Increment the value of b and then assign it to b
print(b)
#Comparison Operators
d=5<4#Returns True or False
print(d)
t=5==5
print(t)
# Logical Operators

e = True or False

# Truth table of 'or' 
print("True or False is ", True or False)
print("True or True is ", True or True)
print("False or True is ", False or True)
print("False or False is ", False or False)

# Truth table of 'and' 
print("True and False is ", True and False)
print("True and True is ", True and True)
print("False and True is ", False and True)
print("False and False is ", False and False)

print(not(True))
x = 10
y = 20
z = 5
result = (x > y) or (y > z) and (z < x)  # Uses both 'or' and 'and'
print(result)  # Output: True
x = 5
y = 10
if x > 2 and y < 20:
    print("Both conditions are true")



