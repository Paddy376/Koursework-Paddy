import math
import quiz
import sqlite3
import pandas as pd
#quiz.c.execute("INSERT INTO quiz(Question,Options,Answer) VALUES ('question?','a,b,c,d','answer.')")

def main():

    quiz.con.commit()
    print(quiz.c.execute("SELECT * FROM quiz ORDER BY id").fetchall())
    quiz.con.close()
    #print(quiz.Handles("s"))
    exit(1)


print(quiz.db_ask(2))

if __name__ == '__main__':
    main()


