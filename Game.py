import random
import tkinter as tk

class GuessingGameGUI:

    def __init__(self, master):
        self.master = master
        self.master.title("Guessing Game")
        self.master.geometry("400x250")

        # A label to show information
        self.info_label = tk.Label(self.master, text="", font=("Helvetica", 12))
        self.info_label.pack(pady=10)
        # A label to show how many guesses are left
        self.guesses_label = tk.Label(self.master, text="")
        self.guesses_label.pack(pady=5)
        # An input box for the user to enter their guess
        self.guess_input = tk.Entry(self.master, width=10, justify='center')
        self.guess_input.pack(pady=5)
        # A button to submit the guess
        self.submit_button = tk.Button(self.master, text="Submit Guess", command=self.check_guess)
        self.submit_button.pack(pady=10)
        # A label to show hint
        self.hint_label = tk.Label(self.master, text="")
        self.hint_label.pack(pady=5)
        # A button to restart the game
        self.restart_button = tk.Button(self.master, text="Restart Game", command=self.start_new_game)
        self.restart_button.pack(pady=10)
        # Start the Game
        self.start_new_game()

    def start_new_game(self):
        # Generate a random number between 1 and 100
        self.number = random.randint(1, 100)
        self.guesses_left = 7

        # Reset the labels to their starting state
        self.info_label.config(text="I have thought of a number between 1 and 100")
        self.guesses_label.config(text=f"You have {self.guesses_left} guesses left.")
        self.hint_label.config(text="Good luck!")
        
        # Re-enable the submit button and clear the input box
        self.submit_button.config(state=tk.NORMAL)
        self.guess_input.delete(0, tk.END)


    def check_guess(self):
        try:
            # Ask the player to enter his guess
            guess = int(self.guess_input.get())
            if guess < 1 or guess > 100:
                # Inform the player to enter a number between 1 and 100
                self.hint_label.config(text="Please enter a number between 1 and 100.")
                return 

            self.guesses_left -= 1
            if guess < self.number:
                # Give a hint to the player
                self.hint_label.config(text="It is low. Think of something higher.")
            elif guess > self.number:
                # Give a hint to the player
                self.hint_label.config(text="It is high. Think of something lower.")
            else:
                # Congratulate the player
                self.info_label.config(text=f"You guessed right! The number was {self.number}")
                self.hint_label.config(text="Game Over! You Win.")
                self.submit_button.config(state=tk.DISABLED)
                return 

            self.guesses_label.config(text=f"You have {self.guesses_left} guesses left.")
            
            if self.guesses_left == 0:
                self.info_label.config(text=f"The number was {self.number}")
                self.hint_label.config(text="Game Over! You Lost.")
                self.submit_button.config(state=tk.DISABLED)

        except ValueError:
            # Handle the case if user enter something other than a number
            self.hint_label.config(text="Wrong input. Please enter a valid number.")
        finally:
            # Clear the input box for the next attempt
            self.guess_input.delete(0, tk.END)

if __name__ == "__main__":
    root = tk.Tk()
    app = GuessingGameGUI(root)
    root.mainloop()