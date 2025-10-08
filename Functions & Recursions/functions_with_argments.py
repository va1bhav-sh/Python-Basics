def goodDay(name,ending):#name and ending are parameter
    print(f"Good Day,{name}")
    print(ending)
    return "done"


goodDay("Vaibhav","Thank you")#vaibhav and thank you are actual 
goodDay("Tanjiro","Thank you")#arguments which are passed to paraemter

a=goodDay("Vaibhav","Thank you")
print(a)
#IF you want to return the value by function in a variable you have to use return with function