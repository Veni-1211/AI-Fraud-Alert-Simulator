# AI Fraud Alert Simulator

A beginner-friendly Python project that simulates basic financial transaction monitoring using predefined conditions to identify potentially suspicious transactions.

## 📌 Project Overview

The AI Fraud Alert Simulator is a command-line Python application that checks transaction details and displays a fraud alert when certain suspicious conditions are triggered.

Users can enter customer details, transaction amounts, and locations. The program evaluates the information using simple rule-based conditions and displays the final transaction status.

**Note:** This is an educational, rule-based simulation. It does not use a trained AI or Machine Learning model and is not intended for real banking or fraud detection.

## ✨ Features

- Check financial transactions.
- Accept customer name, transaction amount, and location.
- Detect transactions above the predefined limit.
- Identify unknown transaction locations.
- Validate transaction amounts.
- Display transaction details.
- Generate fraud alerts for suspicious transactions.
- Display a safe result when no suspicious rules are triggered.
- Process multiple transactions using a continuous menu.

## 🚨 Fraud Detection Rules

The program checks the following conditions:

| Condition | Result |
|---|---|
| Transaction amount is above ₹10,000 | Fraud Alert |
| Transaction location is `unknown` | Fraud Alert |
| Transaction amount is zero or negative | Fraud Alert |
| No suspicious condition is triggered | Transaction Safe |

**Transaction Limit:** ₹10,000

## 🛠️ Technologies Used

- Python 3
- Visual Studio Code

## 📚 Python Concepts Used

- Variables and data types
- User input using `input()`
- Type conversion using `int()` and `float()`
- Arithmetic and comparison operators
- Conditional statements (`if`, `elif`, `else`)
- Boolean values (`True`, `False`)
- `while` loop
- `break` statement

## 📂 Project Structure

```text
AI-Fraud-Alert-Simulator/
│
├── main.py
└── README.md
```

## ▶️ How to Run the Project

1. Install Python 3 on your computer.
2. Clone or download this repository.
3. Open the project folder in Visual Studio Code.
4. Open the terminal.
5. Run the following command:

```bash
python main.py
```

## 💻 Sample Output

```text
AI FRAUD ALERT SIMULATOR
Welcome to AI FRAUD ALERT SIMULATOR

1. Check Transaction
2. Exit

Enter Your Choice: 1
Enter customer name: Rahul
Enter transaction amount: 25000
Enter transaction location: Chennai

--- TRANSACTION DETAILS ---
Customer: Rahul
Amount: Rs. 25000.0
Location: Chennai

--- FRAUD DETECTION ---
Warning: High transaction amount!

--- FINAL RESULT ---
FRAUD ALERT!
Transaction requires further review.
```

## 🎯 Learning Outcome

This project helped me practise Python fundamentals by combining variables, user input, type conversion, conditional statements, Boolean logic, and loops to build a practical command-line simulation.

## 🔮 Future Improvements

- Add transaction type validation.
- Improve location input validation.
- Store transaction history.
- Explore Machine Learning for more advanced fraud detection.

## 👩‍💻 Author

Created as part of my Python learning journey.

---

⭐ If you find this project useful, feel free to explore the code and share your feedback!
