import os

# Get the path of the current working directory
directory_path ='/'

# List the contents of the directory
contents = os.listdir(directory_path)

# Print the contents
for item in contents:
    print(item)
