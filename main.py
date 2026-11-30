from questions import questions
from keypad import get_answer

def play_game():
    score = 0

    for question in questions:
        print(question["question"])

        for choice in question["options"]:
            print(choice)

        answer = get_answer()

        if answer == question["answer"]:
            print("Correct!")
            score += 1
        else:
            print("Incorrect!")

    print("Final Score:", score, "/", len(questions))

play_game()
