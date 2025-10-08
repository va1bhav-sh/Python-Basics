#Write a python program using function to convert Celsius to Fahrenheit. 
def ctof(c):
    fahrenheit = c * (9/5) + 32
    return round(fahrenheit, 2)  # Rounds off to 2 decimal places

a=0
print(ctof(a))