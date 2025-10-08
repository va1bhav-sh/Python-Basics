#Write a program to find out the line number where python is present from ques 6. 
# Open the file 'log.html' in read mode
with open("log.txt") as f:
    lines = f.readlines()  # Read all lines from the file into a list called 'lines'

lineno = 1  # Start with line number 1

# Loop through each line in the file
for line in lines:
    if "python" in line:  # Check if the word 'python' is present in the current line
        print(f"Yes python is present. Line no: {lineno}")  # If found, print line number
        break  # Stop searching after the first match
    lineno += 1  # Move to the next line number

# This else block belongs to the 'for' loop, not the 'if'
# It runs only if the 'for' loop completes WITHOUT a 'break'
else:
    print("No python is not present")
