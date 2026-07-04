import random
import json

choices = ["rock", "paper", "scissors"]
history_file = "history.json"


def load_history():
    """
    Load the player's previous moves from history.json.
    """
    try:
        with open(history_file, "r") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def save_move(move):
    """
    Save the current player move to history.json.
    """
    history = load_history()
    history.append(move)

    with open(history_file, "w") as file:
        json.dump(history, file, indent=4)


def predict_move():
    history = load_history()

    # Need at least 2 moves to detect a pattern
    if len(history) < 2:
        return random.choice(choices)

    last_move = history[-1]

    transitions = {
        "rock": [],
        "paper": [],
        "scissors": []
    }

    # Build transition table
    for i in range(len(history) - 1):
        current = history[i]
        next_move = history[i + 1]
        transitions[current].append(next_move)

    possible_moves = transitions[last_move]

    if not possible_moves:
        return random.choice(choices)

    counts = {
        "rock": possible_moves.count("rock"),
        "paper": possible_moves.count("paper"),
        "scissors": possible_moves.count("scissors")
    }

    predicted = max(counts, key=counts.get)

    print(f"AI Prediction: {predicted}")

    return predicted


def get_computer_move():
    """
    Choose the move that beats the predicted move.
    """
    predicted = predict_move()

    if predicted == "rock":
        return "paper"

    elif predicted == "paper":
        return "scissors"

    elif predicted == "scissors":
        return "rock"

    return random.choice(choices)