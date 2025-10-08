m1=int(input("Marks of subject 1:"))
m2=int(input("Marks of subject 2:"))
m3=int(input("Marks of subject 3:"))
total_percentage=(m1+m2+m3)/300*100
if total_percentage>=40 and m1>=33 and m2>=33 and m3>=33:
    print(f"You are pass:{total_percentage:.2f}")
else:
    print(f"You are fail:{total_percentage:.2f}")    