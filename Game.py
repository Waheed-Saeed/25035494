
import tkinter as tk

# GUI Code
window = tk.Tk()
window.title("Guessing Game")
window.geometry("350x200") #

# A label to show information
info_label = tk.Label(window, text="I have thought of a number between 1 and 100", font=("Helvetica", 12))
info_label.pack(pady=10)

# A label to show how many guesses are left
guesses_label = tk.Label(window, text="You have 7 guesses left.")
guesses_label.pack(pady=5)

# An input box for the user to enter their guess
guess_input = tk.Entry(window, width=10)
guess_input.pack(pady=5)

# A button to submit the guess
submit_button = tk.Button(window, text="Submit Guess")
submit_button.pack(pady=10)

# A label to show hint
hint_label = tk.Label(window, text="")
hint_label.pack(pady=5)


# This starts the gui
window.mainloop()