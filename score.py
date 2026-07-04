class ScoreBoard:
    def __init__(self):
        self.user_score = 0
        self.computer_score = 0
        self.draws = 0

    def user_wins(self):
        self.user_score += 1

    def computer_wins(self):
        self.computer_score += 1

    def draw(self):
        self.draws += 1

    def display(self):
        print("\n===== SCORE =====")
        print(f"You       : {self.user_score}")
        print(f"Computer  : {self.computer_score}")
        print(f"Draws     : {self.draws}")