import random
print("Welcome to the Number Gussing Game!")
secret_number = random.randint(1,10)

guess = 0 

while guess != secret_number:
    guess = int(input("Guess a number between 1 and 10: "))
    if guess < secret_number:
        print("Too Low! Try again.")
    elif guess > secret_number:
        print("Too high! Try again.")
    else:
        print(f"Conratulations You guessed it right. The number was{secret_number}.")