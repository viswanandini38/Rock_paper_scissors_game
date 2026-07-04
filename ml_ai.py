import json
import random
from sklearn.tree import DecisionTreeClassifier

choices = ["rock", "paper", "scissors"]

move_to_num = {
    "rock": 0,
    "paper": 1,
    "scissors": 2
}

num_to_move = {
    0: "rock",
    1: "paper",
    2: "scissors"
}


# Step 2
def load_history():
    try:
        with open("history.json", "r") as file:
            return json.load(file)
    except:
        return []


# Step 3
def prepare_data():
    history = load_history()

    X = []
    y = []

    if len(history) < 2:
        return X, y

    for i in range(len(history) - 1):
        current_move = move_to_num[history[i]]
        next_move = move_to_num[history[i + 1]]

        X.append([current_move])
        y.append(next_move)

    return X, y

def train_model():
    X, y = prepare_data()

    # Need enough data to train
    if len(X) < 3:
        return None

    model = DecisionTreeClassifier(random_state=42)
    model.fit(X, y)

    return model

def predict_move():
    model = train_model()

    # If there isn't enough data, choose randomly
    if model is None:
        return random.choice(choices)

    history = load_history()
    last_move = history[-1]

    last_move_num = move_to_num[last_move]

    prediction = model.predict([[last_move_num]])[0]

    predicted_move = num_to_move[prediction]

    print(f"🤖 ML Prediction: {predicted_move}")

    return predicted_move

def get_computer_move():
    """
    Choose the move that beats the predicted player move.
    """
    predicted = predict_move()

    if predicted == "rock":
        return "paper"

    elif predicted == "paper":
        return "scissors"

    elif predicted == "scissors":
        return "rock"

    return random.choice(choices)