import random
print("Guessing Game \n")

def random_num_guessing_game():
    # Generate a random number between 1 and 100
    number = random.randint(1, 100)
    max_guesses = 7
    guesses_left = max_guesses
    print("I have thought of a number between 1 and 100")

    # Start an infinite loop to keep asking user to guess until he is right
    while guesses_left > 0: 
            print(f"\nYou have {guesses_left} guesses left.")       
            try:
                # Ask the player to enter his guess
                guess = int(input("Guess, what it is? "))
                if guess<1 or guess>100:
                    # Inform the player to enter a number between 1 and 100
                    print("Please enter a number between 1 and 100. Lets try again?")
                    break
                else:  
                    guesses_left -= 1  
                    if guess < number:
                        # Give a hint to the player
                        print("It is low! Think of something higher.")
                    elif guess > number:
                        # Give a hint to the player
                        print("It is high! Think of something lower.")
                    else:
                        # Congratulate the player
                        print("You guessed right! The number was", number)
                        print("Game Over! You Win")
                        break
                    if guesses_left==0:
                        print("Game Over! You Lost")
            except ValueError:
                # Handle the case if user enter something other than a number
                print("Wrong input. Please enter a number.")

random_num_guessing_game()