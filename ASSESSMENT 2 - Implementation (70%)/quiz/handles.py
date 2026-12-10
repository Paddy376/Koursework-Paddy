import sqlite3
def question_handle(question,options,answer):

    print(f"{question}")
    print(f"{options}")
    user_answer = int(input(f"Name your answer: "))
    return user_answer == answer

def db_ask(id):
    con = sqlite3.connect("./data/quiz.db")
    cur = con.cursor()
    question = cur.execute(f"SELECT Answer FROM quiz WHERE id = {id}").fetchone()
    print(f"{question}")