import sqlite3
from logging import exception

"""
Question handling
"""

def question_handle(question,options,answer):

    print(f"{question}")
    print(f"{options}")
    user_answer = int(input(f"Name your answer: "))
    return user_answer == answer
"""
Database Functions
"""

def db_get(id):
    con = sqlite3.connect("./data/quiz.db")
    cur = con.cursor()
    entry = cur.execute(f"SELECT * FROM quiz WHERE id = {id}").fetchone()
    con.close()
    print(f"{entry}")


#Data Base Navigation

def db_add_question(question:str,options,answer:int,id:int=None):
    con = sqlite3.connect("./data/quiz.db")
    c = con.cursor()


    try:
        c.execute(f"INSERT INTO quiz(id,Question,Options,Answer) "
                  f"VALUES (?,?,?,?) ",
            (id,question,options,answer))
    except:
        c.execute(
            f"INSERT INTO quiz(Question,Options,Answer) "
            f"VALUES (?,?,?) ",
            (question, options, answer)
        )

    con.commit()
    con.close()

def db_delete_question(id:int):
    con = sqlite3.connect("./data/quiz.db")
    c = con.cursor()
    c.execute(f"""DELETE FROM quiz WHERE id = {id}""")
    con.commit()
    con.close()