import tkinter as tk
from tkinter import messagebox
import random
import glob
 
def load_image(path_pattern):
    files = glob.glob(path_pattern)
    if not files:
        messagebox.showerror("Error", f"No image found: {path_pattern}")
        return None

    return tk.PhotoImage(file=files[0])

class XOGame:
    def __init__(self, window):
        self.window = window
        self.window.title("X O Game")
        self.window.geometry("500x600")

        self.img_x = load_image("characters/x.png")
        self.img_o = load_image("characters/o.png")

        self.player_score = 0
        self.pc_score = 0

        self.main_frame = tk.Frame(self.window)
        self.main_frame.pack(pady=10)

        self.score_label = tk.Label(
            self.main_frame,
            text=f"You: {self.player_score}   Computer: {self.pc_score}",
            font=("Arial", 14)
        )
        self.score_label.pack()

        self.status_label = tk.Label(
            self.main_frame,
            text="Game in progress...",
            font=("Arial", 14),
            fg="blue"
        )
        self.status_label.pack(pady=5)

        self.restart_btn = tk.Button(
            self.main_frame,
            text="Restart",
            font=("Arial", 12),
            command=self.restart_game
        )
        self.restart_btn.pack(pady=5)

        self.buttons = []
        self.board = [""] * 9

        board_container = tk.Frame(self.main_frame)
        board_container.pack(pady=10)

        for i in range(9):
            btn = tk.Button(
                board_container,
                width=18,
                height=8,
                command=lambda idx=i: self.player_move(idx)
            )
            btn.grid(row=i // 3, column=i % 3, padx=3, pady=3)

            self.buttons.append(btn)

    # ------------------------------------------------
    def player_move(self, index):
        if self.board[index] != "":
            return 

        self.buttons[index].config(image=self.img_x,height=125,width=130)
        self.board[index] = "X"

        winner = self.check_winner()
        if winner:
            self.game_end(winner)
            return

        self.window.after(300, self.computer_move)

    # ------------------------------------------------
    def computer_move(self):
        empty_cells = [i for i, v in enumerate(self.board) if v == ""]
        if not empty_cells:
            self.game_end("Tie")
            return

        index = random.choice(empty_cells)

        self.buttons[index].config(image=self.img_o,height=125,width=130)
        self.board[index] = "O"

        winner = self.check_winner()
        if winner:
            self.game_end(winner)

    # ------------------------------------------------
    def check_winner(self):
        winning_combinations = [
            (0, 1, 2), (3, 4, 5), (6, 7, 8),  
            (0, 3, 6), (1, 4, 7), (2, 5, 8),  
            (0, 4, 8), (2, 4, 6)              
        ]

        for a, b, c in winning_combinations:
            if self.board[a] == self.board[b] == self.board[c] != "":
                return self.board[a] 

        if all(self.board):
            return "Tie"

        return None

    # ------------------------------------------------
    def game_end(self, result):
        if result == "X":
            self.status_label.config(text="You Win!", fg="green")
            self.player_score += 1

        elif result == "O":
            self.status_label.config(text="Computer Wins!", fg="red")
            self.pc_score += 1

        else:
            self.status_label.config(text="Tie! No One Wins", fg="black")
            
        self.score_label.config(
            text=f"You: {self.player_score}   Computer: {self.pc_score}"
        )
        for btn in self.buttons:
            btn.config(state="disabled")

    # ------------------------------------------------
    def restart_game(self):
        self.board = [""] * 9
        self.status_label.config(text="Game in progress...", fg="blue")

        for btn in self.buttons:
            btn.config(image="", state="normal", width=18,height=8)

# ------------------------------------------------
window = tk.Tk()
XOGame(window)
window.mainloop()
