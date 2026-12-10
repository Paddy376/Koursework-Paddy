import math
import quiz
import sqlite3
#import pandas as pd
#quiz.c.execute("INSERT INTO quiz(Question,Options,Answer) VALUES ('question?','a,b,c,d','answer.')")

def main():
    quiz.db_get(3)
    quiz.db_delete_question(4)
    quiz.db_add_question('asdf', 'VBNM',1,420)
    quiz.db_add_question('asdf', 'VBNM', 1, 2)
    quiz.db_add_question('asdf', 'VBNM', 1)
    #print(quiz.Handles("s"))
    exit(1)


print(quiz.db_get(2))

if __name__ == '__main__':
    main()


