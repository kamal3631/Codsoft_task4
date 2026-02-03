import tkinter as tk
import random

# Choices
choices = ["Rock", "Paper", "Scissors"]

user_score = 0
computer_score = 0

def play(user_choice):
    global user_score, computer_score

    computer_choice = random.choice(choices)

    if user_choice == computer_choice:
        result = "It's a Tie!"
    elif (
        (user_choice == "Rock" and computer_choice == "Scissors") or
        (user_choice == "Paper" and computer_choice == "Rock") or
        (user_choice == "Scissors" and computer_choice == "Paper")
    ):
        result = "You Win!"
        user_score += 1
    else:
        result = "You Lose!"
        computer_score += 1

    result_label.config(
        text=f"Your Choice: {user_choice}\nComputer Choice: {computer_choice}\n\n{result}"
    )

    score_label.config(
        text=f"Score\nYou: {user_score} | Computer: {computer_score}"
    )

# GUI Window
root = tk.Tk()
root.title("Rock Paper Scissors Game")
root.geometry("400x350")
root.resizable(False, False)

# Title
tk.Label(root, text="Rock Paper Scissors", font=("Arial", 16, "bold")).pack(pady=10)

# Buttons
button_frame = tk.Frame(root)
button_frame.pack(pady=10)

tk.Button(button_frame, text="Rock", width=10, command=lambda: play("Rock")).grid(row=0, column=0, padx=5)
tk.Button(button_frame, text="Paper", width=10, command=lambda: play("Paper")).grid(row=0, column=1, padx=5)
tk.Button(button_frame, text="Scissors", width=10, command=lambda: play("Scissors")).grid(row=0, column=2, padx=5)

# Result display
result_label = tk.Label(root, text="", font=("Arial", 12), justify="center")
result_label.pack(pady=20)

# Score display
score_label = tk.Label(root, text="Score\nYou: 0 | Computer: 0", font=("Arial", 12))
score_label.pack(pady=10)

#run app
root.mainloop()