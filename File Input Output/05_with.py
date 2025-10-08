f=open("file.txt")
print(f.read())
f.close()
#The same can be written using standard with statement as follows:
with open("file.txt") as f:
    print(f.read())
#The with statement automatically closes the file after the block of code is executed