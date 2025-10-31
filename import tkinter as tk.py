import tkinter as tk
from tkinter import messagebox
import random

# Game data
cards = ["king", "queen", "peon", "thief"]

def get_score(card):
    if card == "king":
        return 500
    elif card == "queen":
        return 400
    elif card == "peon":
        return 300
    elif card == "thief":
        return 0

# Initialize variables
round_num = 0
p1_total = 0
p2_total = 0
player_turn = 1

# Game logic
def play_turn():
    global round_num, p1_total, p2_total, player_turn

    if round_num >= 5:
        messagebox.showinfo("Game Over", "Game already finished!")
        return

    if player_turn == 1:
        card = random.choice(cards)
        p1_card_label.config(text=f"Player 1 got: {card}")
        p1_score = get_score(card)
        play_turn.p1_score = p1_score
        player_turn = 2
        turn_label.config(text="Player 2's Turn")
    else:
        card = random.choice(cards)
        p2_card_label.config(text=f"Player 2 got: {card}")
        p2_score = get_score(card)

        # Compare round
        if play_turn.p1_score > p2_score:
            result_label.config(text="🎉 Player 1 Wins this round!", fg="green")
            p1_total += play_turn.p1_score
        elif p2_score > play_turn.p1_score:
            result_label.config(text="🎉 Player 2 Wins this round!", fg="blue")
            p2_total += p2_score
        else:
            result_label.config(text="🤝 It's a Draw!", fg="gray")

        round_num += 1
        score_label.config(text=f"Round: {round_num}/5 | P1: {p1_total} | P2: {p2_total}")

        if round_num == 5:
            show_final_result()
        else:
            player_turn = 1
            turn_label.config(text="Player 1's Turn")

def show_final_result():
    if p1_total > p2_total:
        winner = "🏆 Player 1 is the FINAL WINNER!"
    elif p2_total > p1_total:
        winner = "🏆 Player 2 is the FINAL WINNER!"
    else:
        winner = "🤝 It's a TIE!"
    messagebox.showinfo("Game Over", f"Final Scores:\nPlayer 1: {p1_total}\nPlayer 2: {p2_total}\n\n{winner}")

# Tkinter UI setup
root = tk.Tk()
root.title("King-Queen-Peon-Thief Game")
root.geometry("420x400")
root.config(bg="#f0f0f0")

title_label = tk.Label(root, text="🎮 King-Queen-Peon-Thief Game 🎮", font=("Arial", 14, "bold"), bg="#f0f0f0")
title_label.pack(pady=10)

turn_label = tk.Label(root, text="Player 1's Turn", font=("Arial", 12), fg="purple", bg="#f0f0f0")
turn_label.pack()

p1_card_label = tk.Label(root, text="Player 1 got: ", font=("Arial", 12), bg="#f0f0f0")
p1_card_label.pack(pady=5)

p2_card_label = tk.Label(root, text="Player 2 got: ", font=("Arial", 12), bg="#f0f0f0")
p2_card_label.pack(pady=5)

result_label = tk.Label(root, text="", font=("Arial", 12, "bold"), bg="#f0f0f0")
result_label.pack(pady=10)

score_label = tk.Label(root, text="Round: 0/5 | P1: 0 | P2: 0", font=("Arial", 11), bg="#f0f0f0")
score_label.pack(pady=10)

play_button = tk.Button(root, text="🎲 Play Turn", font=("Arial", 12, "bold"), bg="orange", fg="white", command=play_turn)
play_button.pack(pady=10)

exit_button = tk.Button(root, text="Exit", font=("Arial", 11), bg="red", fg="white", command=root.destroy)
exit_button.pack(pady=10)

root.mainloop()