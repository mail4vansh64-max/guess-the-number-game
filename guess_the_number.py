#Guess the number game

#Random module
import random
print("Welcome to guess the game challenge.")

nr=random.randint(1,100)
attempt=0

#Main code
#Loop
while True:
    ng=int(input("Enter your guess from 1-100:"))
    attempt+=1
    
    if nr>ng:
        print("Number is greater than:",ng)
    elif nr<ng:
        print("Number is smaller than:",ng)
    else:
        print("Congratulations! You won.")
        print("You took",attempt,"attempts.")
        break
