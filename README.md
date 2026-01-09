# Quizzler Pro 🧠

Quizzler Pro is a dynamic Python trivia application featuring a modern Tkinter GUI, multiple categories, difficulty settings, and a streak-based scoring system. Questions are fetched live from the [Open Trivia Database](https://opentdb.com/).

## 📸 Screenshots

<p align="center">
  <img src="screenshots/main_menu.png" alt="Main Menu" width="45%">
  <img src="screenshots/category_select.png" alt="Category Select" width="45%">
</p>
<p align="center">
  <img src="screenshots/gameplay.png" alt="Gameplay" width="45%">
  <img src="screenshots/feedback_correct.png" alt="Correct Answer" width="45%">
</p>

## ✨ Features

-   **Dynamic Questions**: Fetches trivia questions in real-time.
-   **Categories & Difficulty**: Choose from over 20 categories and 3 difficulty levels.
-   **Streak System**: Earn motivational messages for getting consecutive correct answers.
-   **Timer**: Optional 15-second timer to challenge yourself.
-   **Robust Error Handling**: Automatically retries if the API is busy or if specific questions are unavailable.

## 🛠️ Installation

1.  Clone the repository:
    ```bash
    git clone https://github.com/Mbausam/MyQuizzlerApp.git
    cd MyQuizzlerApp
    ```

2.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```

## 🚀 Usage

Run the application:

```bash
python main.py
```

## 💻 Technologies

-   **Language**: Python 3.10+
-   **GUI**: Tkinter (Standard Lib)
-   **API**: [Open Trivia Database](https://opentdb.com/)
-   **HTTP Client**: `requests`

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

