#. Write a program to print multiplication table of n using for loops in reversed order.
n = int(input("Enter a number: "))
i = 10

while i >= 1:
    print(f"{n} x {i} = {n * i}")  # Using 'x' for multiplication
    i -= 1  # Decrease i by 1 after each iteration
"""n = int(input("Enter a number: "))

for i in range(10, 0, -1):  # Starts from 10 and decreases by 1
    print(f"{n} x {i} = {n * i}")
"""