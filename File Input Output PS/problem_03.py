#  Write a program to generate multiplication tables from 2 to 20 and write it to the 
# different files. Place these files in a folder for a 13 – year old. 
import os  # Import the os module to interact with the operating system (like creating folders)

# Create the folder named 'table' if it doesn't already exist
os.makedirs("table", exist_ok=True)

# Define a function that generates the multiplication table of a number 'n'
def generateTable(n):
    table = ""  # Create an empty string to store the multiplication table lines
    for i in range(1, 11):  # Loop from 1 to 10 (to create 10 lines in the table)
        table += f"{n} X {i} = {n * i}\n"  # Add each line to the table string (e.g., "5 X 2 = 10")
    
    # Open (or create) a file named table_n.txt in the 'table' folder and write the table into it
    with open(f"table/table_{n}.txt", "w") as f:
        f.write(table)  # Write the full table to the file

# Generate multiplication tables from 2 to 20 using the function above
for i in range(2, 21):  # Loop through numbers 2 to 20
    generateTable(i)  # Call the function to create and save the table for each number
