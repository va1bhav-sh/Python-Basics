'''Write a program to greet all the person names stored in a list ‘l’ and which starts 
with S. l = ["Harry", "Soham", "Sachin", "Rahul"]'''
l=["Harry","Sohan","Sachin","Rahul"]
for items in l:
    if items.startswith("S"):
        print(f"Hello {items}")