#Write a program to print the following star pattern.
'''  *
    ***
   ***** for n = 3''' 
n=int(input("Enter a number:"))
for i in  range(1,n+1):
    print(" "*(n-i),end=" ")#calculates how many spaces to print.
    print("*"*(2*i-1),end="")#This prints the stars. Each row has an odd number of stars to form a pyramid.
    print()
