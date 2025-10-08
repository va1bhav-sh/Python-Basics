s={2,43,453,24,"Vaibhav"}
print(s,type(s))
s.add(566)
print(s,type(s))
print(len(s))
s.remove(453)
print(s)
s.pop()#Removes random element from set
print(s)
#Union and Intersection
s1={1,45,6,78}
s2={7,8,1,78}
print(s1.union(s2))
print(s1.intersection(s2))