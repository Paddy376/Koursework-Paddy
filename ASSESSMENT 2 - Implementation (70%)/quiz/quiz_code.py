from .db_nav import no_q as no_q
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
    print(f"Welcome to the quiz!\n"
          f"There are {n} questions.\n"
          f"Good luck!")
    for i in range(0,n-1):

        print(f"{i+1}.")
        answer_handle(1)




    return