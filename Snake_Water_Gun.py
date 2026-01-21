import random

#User input
user = input("user you say snake,water,gun?").lower()
print(user)

#computer input
random_no = random.randint(1,3)
if random_no==1:
    comp = "snake"
    print("Computer said ",comp)

elif random_no==2:
    comp = "water"
    print("Computer said ",comp)   

else:
    comp = "gun"
    print("Computer said ",comp)     


def result(user,comp):
    #compare gun and snake
    if user ==comp:
       return None
    
    #compare gun and snake
    if user=="gun" and comp=="snake":
        return True
    elif user=="snake" and comp=="gun":
        return False
     #compare snake and water
    elif user=="snake" and comp=="water":
        return True
    elif user=="water" and comp=="snake":
        return False
    
    #compare gun and water
    elif user=="water" and comp=="gun":
        return True
    elif user=="gun" and comp=="water":
        return False
    


outcome = result(user,comp)   

if outcome is None:
    print("draw")

if outcome==True:
    print("you won")

if outcome==False:
    print("failed")

     
    
 