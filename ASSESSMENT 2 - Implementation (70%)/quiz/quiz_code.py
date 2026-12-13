
from .db_nav import *
"""
Question handling
"""





def answer_handle(answer:int) -> bool:
    user_input = None
    while user_input == None:
        try:
            user_input = int(input(f"Type your answer: "))
        except:
            print("Please enter a number!")
    return user_input==answer


#
#             This is the main Quiz Function!
#
#

def start_quiz():
    n = no_q()
    score = 0
    print(f"Welcome to the quiz!\n"
          f"There are {n} questions.\n"
          f"Good luck!")
    for i in range(1,n+1):

        print(f"{i}. {get_question(i)}\n"
              f"{get_options(i)}")
        credit = answer_handle(get_answer(i))
        if credit:
            score += 1
            print(f"Correct! Your score is {score}/{n}")
        else:
            print(f"Incorrect. Your score is {score}/{n}")


    print(f"your final score is {score}/{n}!")

    return