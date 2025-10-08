#Write a program to make a copy of a text file “this. txt” 
# Open the original file "this.txt" in read mode
with open("this.txt") as f:
    content = f.read()  # Read the entire content of the file and store it in the variable 'content'

# Open (or create) a new file "this_copy.txt" in write mode
with open("this_copy.txt", "w") as f:
    f.write(content)  # Write the content stored in the variable 'content' into the new file
