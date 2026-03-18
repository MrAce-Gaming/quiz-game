# SMART QUIZ GAME
import time
import random
questions = {
    "What is the capital of Japan?":"tokyo",
    "What is 7 x 8?":"56",
    "Which keyword is used to define a function in Python?":"def",
    "Who wrote Romeo and Juliet?":"william shakespeare",
    "What data type is 'True' in Python?":"bool"
}

def quiz_game():
    score = 0
    questions_list = list(questions.items())
    random.shuffle(questions_list)
    print("Welcome to the ACE QUIZ!")
    time.sleep(1)
    print("You have to provide answers to 5 questions! Let's start!")
    time.sleep(0.5)
    for question, answer in questions_list:
        print(question)
        time.sleep(1)
        user_input = input("What do you think might be the answer to this?: ")
        if user_input.lower() == answer:
            score+=1
            print("Congratulations! Let's move on to the next question.")
            time.sleep(1)
        else:
            print(f"Oops! The actual answer was {answer}, let's move on to the next question.")
            time.sleep(1)

    print("Actually, there is no question left to be asked.")
    time.sleep(0.5)
    print(f"So, you have completed the quiz!, Your score was: {score}")

while True:
    quiz_game()
    replay = input("Do you want to attempt the quiz again? (Y/N): ")
    if replay.lower() != 'y':
        break