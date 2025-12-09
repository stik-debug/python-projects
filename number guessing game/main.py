import random

print("number guessing game")

# randint function to generate a random number between 1 and 100
number = random.randint(1, 100)

chances =0

print ("guess a number between 1 and 100")

while True:
    
    guess = int(input("enter your guess:"))
    
    if guess == number:
        print(f"congratulations! you guessed the number {number} in {chances} chances")
        break
    elif guess < number:
        print("too low! try again")
        
    else:
        print("your guess was high: guess a lower number")
        chances += 1