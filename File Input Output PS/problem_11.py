# #Write a python program to rename a file to “renamed_by_ python.txt.
# with open("old.txt","r") as f:
#     content=f.read()

# with open("renamed_by_python.txt","w") as f:
#     f.write(content)
#MEthod 2
import os  # Import the OS module to interact with the operating system

# Use the rename() function to rename the file
os.rename("old.txt", "renamed_by_python.txt")



# import os — imports the operating system module.

# os.rename("old.txt", "renamed_by_python.txt") — renames the file directly without reading/writing its contents manually.


