import tkinter as tk
import random

choices = ["Rock", "Paper", "Scissors"]

score_user = 0
score_computer = 0


def play(user_choice):
    global score_user, score_computer

    computer_choice = random.choice(choices)

    if user_choice == computer_choice:
        result = "It's a Tie! 🤝"

    elif (
        (user_choice == "Rock" and computer_choice == "Scissors")
        or (user_choice == "Paper" and computer_choice == "Rock")
        or (user_choice == "Scissors" and computer_choice == "Paper")
    ):
        result = "You Win! 🎉"
        score_user += 1

    else:
        result = "Computer Wins! 🤖"
        score_computer += 1

    computer_label.config(
        text="Computer chose: " + computer_choice
    )

    result_label.config(text=result)

    score_label.config(
        text=f"Your Score: {score_user}    Computer Score: {score_computer}"
    )


def stop_game():
    result_label.config(text="Game Stopped! 🛑")

    rock_button.config(state="disabled")
    paper_button.config(state="disabled")
    scissors_button.config(state="disabled")
    stop_button.config(state="disabled")


# Create window
window = tk.Tk()
window.title("Rock Paper Scissors")
window.geometry("500x400")

# Title
title_label = tk.Label(
    window,
    text="🎮 Rock Paper Scissors",
    font=("Arial", 22, "bold")
)
title_label.pack(pady=20)

# Instruction
instruction_label = tk.Label(
    window,
    text="Choose Rock, Paper, or Scissors",
    font=("Arial", 14)
)
instruction_label.pack(pady=10)

# Buttons
rock_button = tk.Button(
    window,
    text="🪨 Rock",
    font=("Arial", 14),
    width=12,
    command=lambda: play("Rock")
)
rock_button.pack(pady=5)

paper_button = tk.Button(
    window,
    text="📄 Paper",
    font=("Arial", 14),
    width=12,
    command=lambda: play("Paper")
)
paper_button.pack(pady=5)

scissors_button = tk.Button(
    window,
    text="✂️ Scissors",
    font=("Arial", 14),
    width=12,
    command=lambda: play("Scissors")
)
scissors_button.pack(pady=5)

# Computer choice
computer_label = tk.Label(
    window,
    text="Computer chose: ---",
    font=("Arial", 13)
)
computer_label.pack(pady=10)

# Result
result_label = tk.Label(
    window,
    text="Make your choice!",
    font=("Arial", 16, "bold")
)
result_label.pack(pady=10)

# Score
score_label = tk.Label(
    window,
    text="Your Score: 0    Computer Score: 0",
    font=("Arial", 13)
)
score_label.pack(pady=10)

# Stop button
stop_button = tk.Button(
    window,
    text="🛑 STOP GAME",     
    font=("Arial", 13, "bold"),
    command=stop_game
)
stop_button.pack(pady=10)

# Start the GUI
window.mainloop()