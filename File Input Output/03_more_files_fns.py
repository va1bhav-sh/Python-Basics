f=open("file.txt")
# lines=f.readlines()
# print(lines,type(lines))
# line1=f.readline()#Read first line
# print(line1,type(line1))
# line2=f.readline()#Read second line
# print(line2,type(line1))
# line3=f.readline()#Read third line
# print(line3,type(line1))
# line4=f.readline()#Read fourth line
# print(line4,type(line1))
# line5=f.readline()#Read fifth line
# print(line5,type(line1))
# for line in f:
#     print(line,end="")#end="" is used to avoid extra new line character
line=f.readline()
while line!="":
    print(line,end="")
    line=f.readline()
f.close()