# 🤖 AI-Based Rock, Paper, Scissors Game

## 📌 Project Overview

This project is an AI-powered Rock, Paper, Scissors game developed in Python. The player competes against a computer that learns from previous moves to make smarter predictions.

The project includes two AI approaches:

* **Rule-Based AI** using move history and pattern analysis.
* **Machine Learning AI** using a Decision Tree Classifier from scikit-learn.

The application stores the player's move history in a JSON file, allowing the AI to improve its predictions over time.

---

## 🚀 Features

* Play Rock, Paper, Scissors against the computer
* AI predicts the player's next move
* Rule-Based AI implementation
* Machine Learning AI implementation
* Stores move history using JSON
* Automatic score tracking
* Round counter
* Displays final game result
* Modular Python project structure

---

## 🛠 Technologies Used

* Python 3
* Object-Oriented Programming (OOP)
* JSON
* scikit-learn
* Decision Tree Classifier
* File Handling

---

## 📂 Project Structure

```text
AI_Rock_Paper_Scissors/
│── main.py
│── game.py
│── ai.py
│── ml_ai.py
│── utils.py
│── score.py
│── history.json
│── requirements.txt
└── README.md
```

---

## 🧠 AI Approaches

### Rule-Based AI

* Stores the player's previous moves.
* Detects move patterns.
* Predicts the player's next move.
* Chooses the best counter move.

### Machine Learning AI

* Reads move history from `history.json`.
* Converts moves into numerical values.
* Creates a training dataset.
* Trains a Decision Tree Classifier.
* Predicts the player's next move.
* Chooses the best counter move.

---

## ▶️ How to Run

### 1. Clone the repository

```bash
git clone https://github.com/viswanandini38/Rock_paper_scissors_game.git
```

### 2. Navigate to the project folder

```bash
cd AI_Rock_Paper_Scissors
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the project

```bash
python main.py
```

---

## 🎮 Game Controls

| Input | Action   |
| ----- | -------- |
| 1     | Rock     |
| 2     | Paper    |
| 3     | Scissors |
| 4     | Quit     |

---

## 📈 Future Enhancements

* Graphical User Interface (Tkinter)
* Deep Learning prediction model
* Game statistics dashboard
* Multiple difficulty levels
* Online multiplayer mode

---

## 📚 Learning Outcomes

Through this project, I learned:

* Python programming
* Object-Oriented Programming
* File handling using JSON
* Artificial Intelligence concepts
* Machine Learning using scikit-learn
* Decision Tree Classifier
* Data preprocessing
* Git and GitHub project management

---

## 👨‍💻 Author

**Mallarpu Viswa Nandini**
