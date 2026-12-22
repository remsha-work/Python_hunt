import random
print("Welcome to the game of Guess the Number correct :)")
original_number = random.randint(1,100)
attempt = 0
while True:
    user_guess = int(input("Enter Your Guess Number: "))
    attempt= attempt+1
    if user_guess == original_number:
        print("Hurray you guess it right !!")
        break
        
    elif user_guess > original_number:
        print("Guess is Too High")
        
    elif user_guess < original_number:
        print("Guess is Too Low")
    
print(f"Correct you took {attempt} attempts.")

