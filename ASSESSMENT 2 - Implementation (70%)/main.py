import math
import quiz
import sqlite3

"""
quiz.db_add_question("question bla blab la?",
    "1)option1,2)option2,3)option3",
    1)
quiz.db_add_question("question bla blab la?",
    "1)option1,2)option2,3)option3",
    3)
quiz.db_add_question("question bla blab la?",
    "1)option1,2)option2,3)option3",
    3,3)
"""

print(quiz.no_q())
def main():
    quiz.start_quiz()
    exit(1)


print(quiz.db_get(2))

if __name__ == '__main__':
    main()


