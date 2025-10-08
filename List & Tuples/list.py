friends=["vaibhav","Mango",43,34.54,False,"Aman","Jinwoo"]
print(friends[5])
friends[0]="Naruto"#Unlike strings lists are mutable
print(friends[0])
print(friends[0:7])
friends.append("Harry")# U can change lists insert at the end
print(friends)
l1=[435,44,66,24,77]
#l1.sort()
#l1.reverse()
print(l1)
l2=["goku","jinwoo","naruto","saitama"]
#l2.insert(2,"vaibhav")#insert at a index
l2.pop(2)#Will delete element at index 2 and return its value.
print(l2)
print(l2.pop(2))#print the return the value
l3 = [1, 8, 7, 2, 21, 15,1]
l3.remove(21)#The remove() method itself does not return a value, so it will print None.
print(l3)
print(l3.count(1))
