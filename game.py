# import random
# computer=random.choice(1, -1 , 0)
# you=int(input("enter any nmbr 1,-1,0"))
# yourdict={
#     "s":1,
#     "gun":-1,
#     "water":0
# }
# print(f"you chose{yourdict[you]}and computer chose {yourdict[computer]}")
# if (computer==you):
#     print("its draw")
# else:
#     if (compuetr==1 and you=-1):
#         print("you win")
#     elif (computer==0 and you=-1):
#         print("you win")
#     elif(computer==1 and you=0):
#         print("you lose")
#     elif (computer==-1 and you=0):    
#         print("you lose")
#     elif (computer==-1 and you=1):
#         print("you lose")
#     elif (computer==0 and you=1):
#         print("you win")  
#     else:
#         print("something went wrong")          
                
import random

computer = random.choice([1, -1, 0])  # ✅ fixed
you = int(input("Enter 1 for Snake, -1 for Gun, 0 for Water: "))

yourdict = {
    1: "Snake",
    -1: "Gun",
    0: "Water"
}

print(f"You chose {yourdict[you]} and computer chose {yourdict[computer]}")

if computer == you:
    print("It's a draw")
else:
    if (computer == 1 and you == -1):
        print("You win")
    elif (computer == 0 and you == -1):
        print("You win")
    elif (computer == 1 and you == 0):
        print("You lose")
    elif (computer == -1 and you == 0):
        print("You lose")
    elif (computer == -1 and you == 1):
        print("You lose")
    elif (computer == 0 and you == 1):
        print("You win")
    else:
        print("Something went wrong")
