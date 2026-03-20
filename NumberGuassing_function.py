import random

def play():
    number = random.randint(1,50)
    guess = 0

    while guess != number:
        guess = int(input("Guess the number(1 to 50)"))

        if guess==number:
            print("Correct guess.......")
        elif guess>number:   
            print("Too high!!!!!!")
        elif guess<number:
            print("Too low!!!!!!!") 
        else:
            print("")   

play()



















