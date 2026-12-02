from questions import questions
from keypad import get_answer, close_keypad
from hardware import show_feedback, close_hardware

def play_game():
    score = 0
    letters = ["A", "B", "C", "D"]

    shuffled_questions = random.sample(questions, len(questions))

    for question in shuffled_questions:
        print()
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
            show_feedback(False)

    print()
    print("Final Score:", score, "/", len(questions))

play_game()
close_keypad()
close_hardware()
