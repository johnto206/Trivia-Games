import random
#brings specific methods, functions, and variables from questions, keypad, and hardware
from questions import questions
from keypad import get_answer, close_keypad
from hardware import show_feedback, close_hardware, led_off

#the corresponding letters (A,B,C,D) assigned to the numbers (1,2,3,4) on the 1x4 keypad
def play_game():
    led_off()
    score = 0
    letters = ["A", "B", "C", "D"]

    if len(questions) == 0:
        print("No trivia questions are available.")
        return

    shuffled_questions = random.sample(questions, len(questions))

    print("Welcome to Trivia Games!")
    print("Use the keypad to select A, B, C, or D.")
    print("")

    for question_number, question in enumerate(shuffled_questions, start=1):
        led_off()
        print()
        print("Question", question_number, "of", len(shuffled_questions))
        print(question["question"])

        for i in range(len(question["options"])):
            print(letters[i] + ". " + question["options"][i])

        print("Press a button to choose your answer.")
        answer = get_answer()

        if answer == question["answer"]:
            print("Correct!")
            score += 1
            show_feedback(True)
        else:
            print("Incorrect!")
            print("Correct answer:", letters[question["answer"]])
            print(question["options"][question["answer"]])
            show_feedback(False)

    print()
    print("Game over!")
    print("Final Score:", score, "/", len(shuffled_questions))


if __name__ == "__main__":
    try:
        play_game()
    except KeyboardInterrupt:
        print("\nGame stopped.")
    finally:
        try:
            close_keypad()
        finally:
            close_hardware()
