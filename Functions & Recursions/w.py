n=int(input("Enter a number:"))
if n%2==0 and n%5==0:
    print(f"{n} is divisible by both 2 and 5")
elif n%2==0 :
    print(f"{n} is divisible by 2 but not by 5")
elif n%5==0 :
    print(f"{n} is divisible by 5 but not by 2")
else:
    print(f"{n} is divisible by none of them")