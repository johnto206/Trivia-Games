# Trivia-Games
ECEGR 2000 Final Project - Trivia Games 
Our final project is a trivia game, where the user is asked a series of questions and selects one of the four possible answer choices through a 1x4 keypad.

## Software Installations needed
* Python3
* GPIO Zero Python Library

## Hardware Materials Needed for Circuit
* A Raspberry Pi 5
* (1) LED
* (1) 1k Ω  resistor
* (1) 330 Ω resistor
* (1)Externally driven piezo buzzer (PKM22EPP-40 mmurata)
* 1x4 membrane input keypad
* PI GPIO-T Plus V2.5 Extension Board (optional)
* Hardware schematic below
 ![Hardware](hardware_schematic.png)

## Files and Code Overview
 * **hardware.py**
   * Tests and controls the LED and buzzer
   * Functions for LED flashing for correct answer
   * Function for buzzer to play for incorrect answer
 * **keypad.py**
   * Takes in user input from the 1x4 keypad and returns the user's selected answer to main
 * **questions.py**
   * List of dictionaries of the 20 questions with four possible answer choices and the index of the correct answer
  * **main.py**
    * Main trivia game run here and displayed in terminal
    * Randomizes the questions from question.py
    * Checks the user's answers to the correct answer
    * State diagram for main.py
      ![Diagram](main_statediagram.png)

## Linux commands to run the game

1. Clone the repository:
   ```bash
   git clone https://github.com/johnto206/Trivia-Games.git
   ```
2. Navigate to the project directory and install dependencies (if needed):
   ```bash
   cd Trivia-Games
   ```
3. Update package:
   ```bash
   sudo apt update
   ```
3. If Python 3 and GPIO Zero not installed, install it before running the game:
   ```bash
   sudo apt install python3 python3-gpiozero
   ```

## How to use
1. Run `main.py` in the terminal
2. Answer the question displayed by pressing the corresponding number on the keypad. (1→A, 2→B, 3→C, 4→D)
3. If answer is correct, the LED flashes
4. If incorrect, buzzer plays a sound
5. Once all problems are answered, final score calculated and displayed on the terminal.

## Optional: Edit the Question Bank
1. Open `question.py`.
2. Add, edit, or delete questions as needed.
3. When adding a new question, follow this exact format:

```python
{
    "question": "Insert your question here",
    "options": [
        "Insert option A",
        "Insert option B",
        "Insert option C",
        "Insert option D"
    ],
    "answer": 0  # 0-indexed: 0 = Option A, 1 = Option B, 2 = Option C, 3 = Option D
}
```
4. After saving changes, repeat "How to use" steps above to run game.

