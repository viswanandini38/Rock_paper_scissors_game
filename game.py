from utils import get_user_move
from ml_ai import get_computer_move
from ai import save_move
from score import ScoreBoard


def start_game():
    score = ScoreBoard()
    round_number = 1

    # Welcome Screen
    print("=" * 50)
    print("🤖 AI-Based Rock, Paper, Scissors Game")
    print("=" * 50)
    print("Rules:")
    print("• Rock beats Scissors")
    print("• Paper beats Rock")
    print("• Scissors beats Paper")
    print("• Enter 4 anytime to Quit")
    print("=" * 50)

    while True:

        print(f"\n{'=' * 15} ROUND {round_number} {'=' * 15}")

        user_move = get_user_move()

        if user_move is None:
            print("\n========== GAME OVER ==========")
            score.display()

            if score.user_score > score.computer_score:
                print("\n🎉 Congratulations! You won the game!")

            elif score.computer_score > score.user_score:
                print("\n💻 Computer won the game!")

            else:
                print("\n🤝 The game ended in a Draw!")

            break

        # Computer chooses its move
        computer_move = get_computer_move()

        print(f"\nYou chose      : {user_move}")
        print(f"Computer chose : {computer_move}")

        # Decide winner
        if user_move == computer_move:
            print("🤝 It's a Draw!")
            score.draw()

        elif (
            (user_move == "rock" and computer_move == "scissors")
            or (user_move == "paper" and computer_move == "rock")
            or (user_move == "scissors" and computer_move == "paper")
        ):
            print("🎉 You Win This Round!")
            score.user_wins()

        else:
            print("💻 Computer Wins This Round!")
            score.computer_wins()

        # Save player's move for AI learning
        save_move(user_move)

        # Display score
        score.display()

        # Move to the next round
        round_number += 1