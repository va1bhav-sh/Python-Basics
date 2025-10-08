marks={
    "vaibhav":78,
    "Rohan":45,
    "Aman":42,
    0:"Harry"
}
print(marks.items())
print(marks.keys())#lefthandside are keys
print(marks.values())#righthandside are values
marks.update({"vaibhav":79,"Renuka":80})#U can update key values and add key in dictionary
print(marks)
print(marks.get("vaibhav1"))#:It will get none if key value does not exist
#print(marks["vaibhav1"])#It will return error
Aman=marks.pop("Aman","Not Found")#Removes and returns the value for a specific key.
print(Aman)
print(marks)
for key in marks:
    print(key)
for value in marks.values():
    print(value)
for key, value in marks.items():
    print(key, value)


