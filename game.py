import random

number= random.randint(1,30)

attempts = 0
print("I have selected a number between 1 and 30. Try to guess it!")

while True:
    guess = int(input("Enter your guess: "))
    attempts+=1

    if(guess<number):
        print("Too low!")
    elif guess>number:
        print("Too high!")
    else:
        print(f"Correct! you guessed it in {attempts} attempts.")
        break