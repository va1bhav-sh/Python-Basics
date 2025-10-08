# Repeat program 4 for a list of such words to be censored.
words=["Donkey","bad","ganda"]
with open("file.txt","r") as f:
    content=f.read()
#This loop runs once for each word in your list:
for item in words:
    content=content.replace(item,"#"*len(item))
with open("file.txt","w") as f:
    f.write(content)