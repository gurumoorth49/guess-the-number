#guess the number
import random
number=random.randint(1,100)
print(" Guess the number... ")
attempt=1
while attempt<8:
    
    try:
        user_number=int(input(" Enter your number... "))
    except ValueError:
        print(" invalid ")
        continue
    if user_number<=100 and user_number>=1:
        attempt += 1
        if number==user_number:
            print(" You Won...! ")
            break
        elif number>user_number:
                print(" Too Low... ")
        elif number<user_number:
            print(" Too High... ")
    else:
        print(" invalid ")
        
       
    
else:
    print(" Loss the game... ")
    print(" The number was ",number)

    
    
    
    