import sqlite3

"""
Database Functions
"""

def db_get(id) -> tuple:
    con = sqlite3.connect("./data/quiz.db")
    cur = con.cursor()
    entry = cur.execute(f"SELECT * FROM quiz WHERE id = {id}").fetchone()
    con.close()
    return entry


#Data Base Navigation

def db_add_question(question:str,options:str,answer:int,id:int=None)-> None:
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

def db_delete_question(id:int) -> None:
    con = sqlite3.connect("./data/quiz.db")
    c = con.cursor()
    c.execute(f"""DELETE FROM quiz WHERE id = {id}""")
    con.commit()
    con.close()



#Misc functions

def no_q() -> int:
    n = 0
    con = sqlite3.connect("./data/quiz.db")
    c = con.cursor()
    frame = c.execute(f"SELECT * FROM quiz").fetchall()

    try:
        n=len(frame)
    except:
        n = 0
    con.close()

    return n

def get_question(id:int) -> str:
    frame = db_get(id)
    return frame[1]

def get_options(id:int) -> str:
    frame = db_get(id)
    return frame[2]

def get_answer(id:int) -> int:
    frame = db_get(id)
    return frame[3]
