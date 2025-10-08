# Snake Water Gun Game
#1 for snake -1 for water and 0 for gun
import random
computer= random.choice([-1, 0, 1])
youstr = input("Enter your choice (Gun/Snake/Water): ").capitalize()#Case-insensitive input: Capitalization might cause a KeyError. Add .capitalize() to handle that.
choice_dict={"Gun":0,
             "Snake":1,
             "Water":-1}
you=dict[youstr]
revdict={0:"Gun",
         1:"Snake",
        -1:"Water"}
print(f"You Choose {revdict[you]} and computer chooses {revdict[computer]}")
if computer==you:
    print("It's a Draw")
else:
    if computer==0 and you==1:
        print("You Lose!")
    elif computer==0 and you==-1: 
        print("You Win!")
    elif computer==1 and you==0:
        print("You Win!")
    elif computer==1 and you==-1:
        print("You Lose!")
    elif computer==-1 and you==0:
        print("You Lose!")
    elif computer==-1 and you==1:
        print("You Win!")   
    else:
        print("Something Went Wrong!")     
