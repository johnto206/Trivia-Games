# Trivia-Games
ECEGR 2000 Final Project - Trivia Games 
Our final project is a trivia game, where the user is asked a series of questions and selects one of the four possible answer choices through a 1x4 keypad.

## Software Installations needed
* Python3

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
 * **keypad.py**
   * Takes in user input from the 1x4 keypad and returns the user's selected answer
 * **questions.py**
   * Dictionary of 20 questions that 

## Linux commands to run the game

1. Clone the repository:
   ```bash
   git clone https://github.com
   ```
2. Navigate to the project directory and install dependencies:
   ```bash
   cd project-name
   npm install
   ```

## How to use
1. Run main.py
2. Answer the question displayed by pressing the corresponding number on the keypad. (1→A, 2→B, 3→C, 4→D)
3. If answer is correct, the 
4. Once all problems are answered, final score calculated and displayed on the terminal




