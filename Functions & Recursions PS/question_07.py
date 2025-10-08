# Write a python function to remove a given word from a list ad strip it at the same time.
def remove(l,word):#Takes two parameters
    n=[]#Create a empty list
    for items in l:
        if not(items==word):#Only proceed if the item is not exactly equal to the word
            n.append(items.strip(word))
    return n
list=["Rohan","Sohan","aman","an"]
print(remove(list,"an"))
