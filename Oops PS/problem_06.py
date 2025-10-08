from random import randint
class Train:
    def __init__(slf,trainNo):
        slf.trainNo=trainNo
    def book(slf,fro,to):
        print(f"Ticket is booked in train no :{slf.trainNo} from {fro} to {to}")
    def getStatus(slf):
        print(f"Train no: {slf.trainNo} is running on time")
    def getFare(slf,fro,to):
        print(f"Ticket fare in train no: {slf.trainNo} from {fro} to {to} is ${randint(222,5556)}")

t=Train(2324)
t.book("Lucknow","Chopan")
t.getStatus()
t.getFare("Lucknow","Chopan")

#Yes, in Python, self is not a keyword — it's just a naming convention.
#  You can change self to any valid variable name like slf, harry, this, etc., 
# and the code will still work as long as you use the new name consistently inside the method.