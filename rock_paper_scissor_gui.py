import tkinter as tk
from tkinter import ttk
import random

class RockPaperScissorsGUI:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("Rock Paper Scissors")
        self.window.geometry("400x500")
        
        # Initialize scores
        self.player_score = 0
        self.computer_score = 0
        self.high_score = 0  # High score feature

        # Scoreboard counters
        self.player_wins = 0
        self.computer_wins = 0
        self.ties = 0
        
        # Create and pack widgets
        self.create_widgets()
        
    def create_widgets(self):
        # Style configuration
        style = ttk.Style()
        style.configure('Game.TButton', padding=10, font=('Helvetica', 12))
        style.configure('Game.TLabel', font=('Helvetica', 12))
        
        # Title
        title = ttk.Label(self.window, text="Rock Paper Scissors", 
                         font=('Helvetica', 20, 'bold'))
        title.pack(pady=20)
        
        # Buttons frame
        button_frame = ttk.Frame(self.window)
        button_frame.pack(pady=20)
        
        # Game buttons
        self.rock_btn = ttk.Button(button_frame, text="Rock", 
                                 style='Game.TButton', command=lambda: self.play("rock"))
        self.rock_btn.pack(side=tk.LEFT, padx=5)
        
        self.paper_btn = ttk.Button(button_frame, text="Paper", 
                                  style='Game.TButton', command=lambda: self.play("paper"))
        self.paper_btn.pack(side=tk.LEFT, padx=5)
        
        self.scissors_btn = ttk.Button(button_frame, text="Scissors", 
                                    style='Game.TButton', command=lambda: self.play("scissors"))
        self.scissors_btn.pack(side=tk.LEFT, padx=5)
        
        # Result labels
        self.computer_choice_label = ttk.Label(self.window, text="", style='Game.TLabel')
        self.computer_choice_label.pack(pady=10)
        
        self.result_label = ttk.Label(self.window, text="", style='Game.TLabel')
        self.result_label.pack(pady=10)
        
        # Score frame
        score_frame = ttk.Frame(self.window)
        score_frame.pack(pady=20)
        
        self.score_label = ttk.Label(score_frame, 
                                   text=f"Score - You: {self.player_score}, Computer: {self.computer_score}",
                                   style='Game.TLabel')
        self.score_label.pack()

        # High score label
        self.high_score_label = ttk.Label(score_frame,
                                          text=f"High Score: {self.high_score}",
                                          style='Game.TLabel')
        self.high_score_label.pack()

        # Detailed scoreboard
        scoreboard_frame = ttk.LabelFrame(self.window, text="Scoreboard")
        scoreboard_frame.pack(pady=10, fill="x", padx=20)

        self.player_wins_label = ttk.Label(scoreboard_frame,
                                           text=f"Player Wins: {self.player_wins}",
                                           style='Game.TLabel')
        self.player_wins_label.pack(anchor="w", padx=10, pady=2)

        self.computer_wins_label = ttk.Label(scoreboard_frame,
                                             text=f"Computer Wins: {self.computer_wins}",
                                             style='Game.TLabel')
        self.computer_wins_label.pack(anchor="w", padx=10, pady=2)

        self.ties_label = ttk.Label(scoreboard_frame,
                                    text=f"Ties: {self.ties}",
                                    style='Game.TLabel')
        self.ties_label.pack(anchor="w", padx=10, pady=2)

        # Quit button
        self.quit_btn = ttk.Button(self.window, text="Quit", 
                                 style='Game.TButton', command=self.window.destroy)
        self.quit_btn.pack(pady=20)
        
    def get_computer_choice(self):
        return random.choice(['rock', 'paper', 'scissors'])
        
    def determine_winner(self, player, computer):
        if player == computer:
            return "Tie!"
        elif (player == "rock" and computer == "scissors") or \
             (player == "paper" and computer == "rock") or \
             (player == "scissors" and computer == "paper"):
            return "You win!"
        else:
            return "Computer wins!"
            
    def play(self, player_choice):
        computer_choice = self.get_computer_choice()
        self.computer_choice_label.config(text=f"Computer chose: {computer_choice}")
        
        result = self.determine_winner(player_choice, computer_choice)
        self.result_label.config(text=result)
        
        if result == "You win!":
            self.player_score += 1
            self.player_wins += 1
        elif result == "Computer wins!":
            self.computer_score += 1
            self.computer_wins += 1
        else:  # Tie!
            self.ties += 1

        # Update high score if needed
        if self.player_score > self.high_score:
            self.high_score = self.player_score
            self.high_score_label.config(text=f"High Score: {self.high_score}")

        self.score_label.config(text=f"Score - You: {self.player_score}, Computer: {self.computer_score}")

        # Always update detailed scoreboard (fix: moved outside conditional branches)
        self.player_wins_label.config(text=f"Player Wins: {self.player_wins}")
        self.computer_wins_label.config(text=f"Computer Wins: {self.computer_wins}")
        self.ties_label.config(text=f"Ties: {self.ties}")

    def run(self):
        self.window.mainloop()

if __name__ == "__main__":
    game = RockPaperScissorsGUI()
    game.run()